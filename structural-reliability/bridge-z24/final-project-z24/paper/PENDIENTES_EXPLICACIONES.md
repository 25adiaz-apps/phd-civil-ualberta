# Pendientes de explicación del paper

Ideas, justificaciones, decisiones y cifras de la narrativa del notebook que no están en `z24_early_damage_detection.tex`. Solo se describe qué falta; la redacción es tuya.

- **Origen:** las celdas son las de `notebook/narrative_backup.md`, numeradas como en la versión del notebook anterior a la simplificación (commit 048d2e2).
- **Respaldo:** las tablas y figuras "del notebook" usan esa misma numeración anterior. Las del paper se indican como "del paper".

## 1. Ideas del notebook que faltan en el paper

### 2. Metodología (introducción de la sección)

1. **Sección del paper:** 2. Metodología.
   **Origen:** encabezado del notebook, celda 0 ("Principio"), y sección 7, celda 64.
   **Qué falta:** decir de forma explícita el principio no supervisado. Todas las decisiones (variables, modelos, hiperparámetros, λ, percentil y límite) se toman solo con el puente sano. Los datos con daño se usan solo en la evaluación final. Ya figura en `PENDIENTES.md` (2.3).
   **Respaldo:** división de los datos (Tabla 3 y Fig. 5 del paper).

### 2.A Datos

2. **Sección del paper:** 2.A Datos.
   **Origen:** sección 2, celda 6.
   **Qué falta:** la dispersión de las frecuencias es mayor bajo 0 °C que sobre 0 °C.
   **Respaldo:** Figura 1 del notebook (Fig. 3 del paper). Tabla 5 del paper: el RMSE bajo 0 °C es entre 2 y 3 veces el RMSE sobre 0 °C.

### 2.C División de los datos y validación

3. **Sección del paper:** 2.C División de los datos y validación.
   **Origen:** sección 4.1, celda 13.
   **Qué falta:** por qué los conjuntos de prueba son bloques continuos y no mediciones al azar: las mediciones de horas seguidas son casi iguales y darían un error optimista. Hoy el paper da esa razón solo para los folds.
   **Respaldo:** Fig. 5 del paper.

4. **Sección del paper:** 2.C División de los datos y validación.
   **Origen:** sección 4.1, celda 13.
   **Qué falta:** por qué hay una prueba con el puente sano en verano: los daños se aplicaron en verano.
   **Respaldo:** Tabla 3 y Fig. 5 del paper.

5. **Sección del paper:** 2.C División de los datos y validación.
   **Origen:** sección 4.1, celdas 13 a 16.
   **Qué falta:** las fechas de los otros dos pares de semanas candidatos para la prueba de invierno (01-12 al 14-12-1997 y 12-01 al 25-01-1998) y sus mediciones bajo 0 °C en la prueba. El paper solo da las que quedarían en el entrenamiento (573 y 581).
   **Respaldo:** Tabla 2 del notebook (`results/table_not_in_the_paper_winter_test_candidates.csv`).

6. **Sección del paper:** 2.C División de los datos y validación.
   **Origen:** sección 4.2, celdas 19 y 20.
   **Qué falta:** los episodios de helada del entrenamiento: 23 en total, 7 de más de un día y el más largo de 8.6 días. Sirven de contexto para comparar los bloques de una semana con los de un mes.
   **Respaldo:** salida de la celda de episodios de helada (bloque A.3).

### 2.D Modelo del comportamiento sano

7. **Sección del paper:** 2.D Modelo del comportamiento sano.
   **Origen:** sección 5.1, celda 25 (Ec. 3 del notebook).
   **Qué falta:** el significado de la ordenada del modelo con dos pendientes: θ0 es la frecuencia a 0 °C. El paper ya explica las dos pendientes.
   **Respaldo:** Tabla 6 del paper.

### 2.D.1 Variables de entrada

8. **Sección del paper:** 2.D.1 Variables de entrada.
   **Origen:** sección 5.2, celda 33.
   **Qué falta:** el mecanismo físico de la historia: el calor entra y sale por la superficie y avanza hacia el interior, por lo que el tablero se enfría y se calienta con retraso respecto al pavimento.
   **Respaldo:** Fig. 7 del paper (mejora con cada ventana).

9. **Sección del paper:** 2.D.1 Variables de entrada.
   **Origen:** sección 5.3, celda 42.
   **Qué falta:** por qué √I es una variable candidata. La rigidez bajo 0 °C depende de cuánto se ha congelado la estructura en profundidad, y el índice se usa en ingeniería de pavimentos y suelos para estimar la profundidad de congelamiento.
   **Respaldo:** Tabla 7 del notebook (`results/table_not_in_the_paper_freezing_index.csv`).

### 2.D.2 Modelos candidatos

10. **Sección del paper:** 2.D.2 Modelos candidatos.
    **Origen:** sección 5.4, celda 48.
    **Qué falta:** la semilla fija de la red neuronal (42), que hace reproducibles los pesos iniciales y la parte separada para la parada temprana.
    **Respaldo:** código del bloque A.6 (`random_state=SEED`).

### 2.D.3 Criterio de selección

11. **Sección del paper:** 2.D.3 Criterio de selección.
    **Origen:** sección 6.1, celda 54.
    **Qué falta:** dos ideas:
    - la regla de un error estándar es una heurística: usar un error estándar es una convención, como el 95 % de un intervalo de confianza;
    - el modelo más simple cambia menos al reentrenarlo.
    **Respaldo:** Tabla 8 y Fig. 9 del paper.

### 2.E Sistema de detección

12. **Sección del paper:** 2.E Sistema de detección.
    **Origen:** sección 7.2, celda 68.
    **Qué falta:** si los residuos fueran normales, la media de D² del puente sano sería 3 (el número de modos).
    **Respaldo:** la media de D² en el entrenamiento es 3.00 y la mediana 1.25 (`key_numbers.json`: `training_D2_mean`, `training_D2_median`).

13. **Sección del paper:** 2.E Sistema de detección.
    **Origen:** sección 7.3, celda 70.
    **Qué falta:**
    - el peso de la medición de hace k horas en el EWMA, λ(1−λ)^k;
    - el efecto de λ: con λ grande, Z reacciona rápido pero tiene más ruido; con λ pequeño, resiste las horas aisladas pero responde lento;
    - con λ = 1 no hay suavizado.
    **Respaldo:** Fig. 11 del paper.

14. **Sección del paper:** 2.E Sistema de detección.
    **Origen:** sección 7.3, celda 70 (Tabla 12 del notebook).
    **Qué falta:** un ejemplo ilustrativo del cálculo de Z que muestra la diferencia entre una hora anómala aislada y un cambio sostenido. Usa valores supuestos, no del puente.
    **Respaldo:** Tabla 12 del notebook (ilustrativa).

15. **Sección del paper:** 2.E Sistema de detección.
    **Origen:** sección 7.4, celda 72 (Ec. 10 del notebook).
    **Qué falta:** cómo se calcula el percentil del límite: posición k = p/100·(n − 1), contando desde 0, con interpolación lineal.
    **Respaldo:** $Z_\text{lím}$ = 8.26 (`key_numbers.json`: `Z_limit`).

### 3.D Detección del daño

16. **Sección del paper:** 3.D Detección del daño.
    **Origen:** sección 6.2, celda 63.
    **Qué falta:** el RMSE de los bloques de prueba frente al de validación. El paper compara medias y desviaciones estándar, no el RMSE.
    - Invierno: 0.023, 0.050 y 0.117 Hz.
    - Verano: 0.041, 0.076 y 0.089 Hz.
    **Respaldo:** Tabla 10 del notebook (Tabla 9 del paper, columna RMSE; `results/table_9_paper.csv`).

17. **Sección del paper:** 3.D Detección del daño.
    **Origen:** sección 7.1, celda 68.
    **Qué falta:** la distribución de los residuos tiene el centro más estrecho que la normal, además de las colas más pesadas.
    **Respaldo:** Figura 14 del notebook (histogramas).

18. **Sección del paper:** 3.D Detección del daño.
    **Origen:** sección 7.3, celda 70.
    **Qué falta:** las pocas horas con D² muy alto del entrenamiento corresponden a los puntos aislados de la Fig. 3 del paper (errores de identificación).
    **Respaldo:** máximo de D² = 101 (`training_D2_max`) y Figura 1 del notebook.

19. **Sección del paper:** 3.D Detección del daño.
    **Origen:** sección 7.5, celda 78.
    **Qué falta:** la distribución de Z del puente sano: la mayoría de los valores está entre 1 y 5, con una cola larga que queda sobre el límite.
    **Respaldo:** Figura 15 del notebook.

20. **Sección del paper:** 3.D Detección del daño.
    **Origen:** sección 8.1, celda 85.
    **Qué falta:** la duración del error de identificación del 15-07-1998, de unas 8 horas. El paper dice "unas pocas horas".
    **Respaldo:** Figura 17b del notebook (`results/all_blocks_detection.csv`).

### 4. Discusión

21. **Sección del paper:** 4. Discusión (todavía en esquema).
    **Origen:** sección 9.3, celda 92.
    **Qué falta:** la razón de la limitación "daño solo en verano": en invierno los residuos tienen más dispersión.
    **Respaldo:** Tabla 5 del paper (RMSE bajo 0 °C entre 2 y 3 veces el RMSE sobre 0 °C).
    **Estado:** hecho.

22. **Sección del paper:** 4. Discusión (todavía en esquema).
    **Origen:** sección 9.3, celda 92.
    **Qué falta:** como la temperatura se mide solo en la superficie, las medias de las horas anteriores y el índice de congelamiento son aproximaciones del estado térmico del puente. El esquema solo dice "solo la temperatura del pavimento".
    **Respaldo:** sección 2.D.1 del paper.
    **Estado:** hecho.

Pendientes de la Discusión (comentarios `% PENDIENTE (usuario)` en el .tex):

1. **Resuelto.** Papel de la distancia de Mahalanobis, el EWMA y el límite por percentil. Ideas: Mahalanobis para no depender de un solo modo y para tomar en cuenta escalas distintas y residuos correlacionados; EWMA frente al índice sin suavizar (AUC de 0.994 frente a 0.989) y elección de lambda y del percentil sin usar los datos del daño; límite por percentil porque los residuos tienen colas más pesadas que la normal.
2. **Resuelto.** Comparación con otros estudios del Z24 (retraso de detección o AUC; 2 o 3 referencias por buscar).
3. **Resuelto.** RMSE de validación cruzada optimista (el modelo se eligió con los mismos folds); alternativa: reportar el RMSE con los conjuntos sanos de prueba o usar validación cruzada anidada.
4. **Resuelto.** Sobreajuste en f1 (RMSE de ajuste 0.0217 Hz frente a 0.0328 Hz de validación, cociente 0.66; en f2 y f3, cerca de 0.9). Posible corrección: más regularización o una red más pequeña solo para f1, y parada temprana con datos separados por semanas en lugar de un 10% al azar.

## 2. Cifras de `appendix/consistency_report.md` que no aparecen en el paper

Clasificación de las 23 cifras:
- **Otro valor:** el paper da un valor distinto.
- **Redondeo distinto:** misma cifra redondeada de otra forma.
- **En palabras:** el paper da la misma idea con palabras o con un rango que la incluye.
- **No la menciona.**

| # | Cifra (`key_numbers.json`) | Notebook | Paper | Clasificación |
|---|---|---|---|---|
| 1 | `preparation_median_change_f2_percent` | −4.7 % | "disminuyó un 4.7 %" (2.B) | En palabras |
| 2 | `pavement_2s_rmse_ratio_below_above_f1` | 3.1 | "entre 2 y 3 veces" (3.A) | En palabras |
| 3 | `pavement_minus_slab_2s_rmse_f1` | 0.003 Hz | "entre 0.001 y 0.004 Hz" (3.A) | En palabras |
| 4 | `two_slope_theta2_f1` | −0.0855 | "− 0.0855" en la ecuación del modo 1 (3.A) | En palabras: la verificación no la encuentra porque el signo está separado del número |
| 5 | `pavement_2s_rmse_ratio_below_above_f2` | 2.1 | "entre 2 y 3 veces" (3.A) | En palabras |
| 6 | `two_slope_theta2_f2` | −0.1203 Hz/°C | — | No la menciona (la Tabla 6 da la pendiente bajo 0 °C, −0.1187) |
| 7 | `two_slope_slope_ratio_f2` | −71 | "cambió de signo" (3.A) | En palabras |
| 8 | `pavement_2s_max_residual_near_zero_f2` | 0.59 Hz | "de hasta 0.4 Hz" (3.A) | **Otro valor**: solo 5 de 1091 mediciones entre −2 y 3 °C pasan de 0.4 Hz |
| 9 | `pavement_2s_mean_below_minus3_text_f2` | 0.00 Hz | — | No la menciona en el texto (la Tabla 7 da −0.003) |
| 10 | `pavement_2s_rmse_ratio_below_above_f3` | 2.0 | "entre 2 y 3 veces" (3.A) | En palabras |
| 11 | `two_slope_theta2_f3` | −0.2155 Hz/°C | — | No la menciona (la Tabla 6 da la pendiente bajo 0 °C) |
| 12 | `pavement_2s_max_residual_near_zero_f3` | 0.52 Hz | "de hasta 0.4 Hz" (3.A) | **Otro valor**: solo 7 de 1091 mediciones pasan de 0.4 Hz |
| 13 | `linear_T_slab_no_history_rmse_f1` | 0.0376 Hz | 0.038 en la Tabla 5 | No la menciona con 4 decimales |
| 14 | `linear_T_slab_no_history_rmse_f2` | 0.0814 Hz | 0.081 en la Tabla 5 | No la menciona con 4 decimales |
| 15 | `linear_T_slab_no_history_rmse_f3` | 0.1199 Hz | 0.120 en la Tabla 5 | No la menciona con 4 decimales |
| 16 | `linear_freezing_mean_below_minus3_f2` | −0.016 Hz | — | No la menciona (el paper solo da $f_1$ y $f_3$) |
| 17 | `grid_deep_layers_mean_rmse_spread_f2` | 0.001 Hz | "menos de 0.002 Hz" (3.B) | En palabras |
| 18 | `summer_test_residual_mean_f1` | −0.009 Hz (−0.00946) | −0.010 (Tabla 9) | **Redondeo distinto** |
| 19 | `summer_test_residual_mean_f3` | 0.027 Hz (0.02746) | 0.028 (Tabla 9) | **Redondeo distinto** |
| 20 | `damaged_test_residual_mean_f2` | −0.410 Hz (−0.41046) | −0.411 (Tabla 9 y texto de 3.D) | **Redondeo distinto** |
| 21 | `summer_test_min_residual_f1` | −0.32 Hz (−0.3250) | "hasta −0.33 Hz" (3.D) | **Redondeo distinto** |
| 22 | `residual_correlation_min` | 0.26 (0.2646) | "de 0.27 a 0.39" (3.D) | **Redondeo distinto** |
| 23 | `beyond_3sd_percent_f2` | 1.5 % | "entre el 1.4 y el 2.1 %" (3.D) | En palabras |

Hay además una cifra que la verificación da por encontrada sin estarlo. `pavement_2s_max_residual_near_zero_f1` vale 0.26 Hz y el paper dice "de hasta 0.15 Hz en $f_1$" (3.A): **otro valor**. La verificación la dio por encontrada porque 0.26 aparece en la misma sección como residuo medio de $f_3$ bajo −3 °C.

## 3. Tablas y figuras del paper sin bloque del anexo

| Elemento | Origen | Qué haría falta para vincularlo |
|---|---|---|
| Fig. 1 (esquema del método) | Dibujo sin datos, `paper/make_figures.py` (paso 8) | Nada de cálculo. Basta anotarla en `mapping.csv` como "drawing, paper/make_figures.py" (hecho en esta pasada). |
| Fig. 2 (puente y sensores) | Dibujo sin datos, `paper/make_figures.py` (paso 5); posiciones leídas de los planos de la documentación del EMS | Igual que la Fig. 1; si se quiere trazar, citar la documentación (Z24-EMS-readme y C11-Appendices) como fuente de las posiciones. |
| Tabla 1 (temperaturas por estación) | Se calculaba en `notebook/paper_results.ipynb` | Pasar el cálculo al bloque A.1 del notebook (hecho en esta pasada). |
| Tabla 2 (acelerómetros) | Ubicación y dirección de cada canal: documentación de los datos. Descarte de canales: inspección de los datos crudos | Anotada en `mapping.csv` como "source: data documentation, no code". Para vincular los descartes con código, `data/ems_inventory.csv` ya permite calcularlos: solo 8 de los 16 canales tienen datos (03, 05, 06, 07, 10, 12, 14 y 16) y el canal 10 tiene desviación estándar nula en el 60.2 % de las mediciones. Ese cálculo podría ir en el bloque A.2. |

## Ideas para la Discusión (movidas desde Resultados)

- **Hecho:** Es decir, los modelos mantuvieron su precisión bajo $0\,^\circ$C en semanas que no vieron, sin indicios de sobreajuste.
- **Hecho:** Esto se debe a que el primer descenso de la pila bajó el residuo de $f_2$ unos 0.41~Hz, alrededor de 7 desviaciones estándar de cualquiera de los dos modelos; frente a un cambio de ese tamaño, la diferencia de precisión entre los modelos no influyó en la detección.
- **Hecho:** Por ello, la distancia de Mahalanobis (Ec.~\eqref{eq:mahalanobis}) era necesaria para combinar los tres residuos: si se sumaran directamente, $f_3$ dominaría el índice de daño, y si se trataran como independientes, los episodios en que los tres residuos se alejan a la vez pesarían de más.
- **Hecho:** Explicar por qué ningún modelo corrigió la dispersión de $f_1$ cerca de 0 °C (Fig. 6a, d, g y j) y relacionarlo con la falsa alarma de invierno del 16–17.12.

## Pendientes de la Sección 3.C (Selección del modelo)

- **Resuelto:** Interpretar la diferencia entre el RMSE de ajuste y el de la validación cruzada de las redes elegidas (párrafo "Para revisar si las redes elegidas se sobreajustaron..."; comentario `% PENDIENTE (usuario)` en el .tex).
- **Resuelto:** Interpretar si $\sqrt{I}$ ayuda a la red (párrafo "También se entrenaron las tres redes elegidas sin $\sqrt{I}$..."; comentario `% PENDIENTE (usuario)` en el .tex).
