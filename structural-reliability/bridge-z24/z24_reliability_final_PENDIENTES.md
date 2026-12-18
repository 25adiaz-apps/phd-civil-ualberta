# Pendientes del notebook final (z24_reliability_final.ipynb)

## Reglas para los prompts siguientes
- Notebook entregable: código simple para principiantes (sin clases, lambdas, comprensiones de listas ni pandas encadenado); texto sencillo y directo: procedimiento, concepto de clase y razón de cada decisión; sin explicar notación ni detalles de archivos o código.
- Orden lógico: cada decisión se demuestra con la evidencia mostrada antes; sin usar resultados de otros notebooks ni de secciones posteriores. Las reglas de decisión se escriben antes de los resultados.
- Celdas de cálculo visibles; celdas que solo muestran tablas o figuras con la etiqueta "hide-input" y metadata jupyter.source_hidden = true.
- Mantener los comentarios y consultas del usuario ("comentario:" / "consulta:") hasta que se atiendan.
- Datos de entrada: carpeta reliability-final-data/.
- Alcance: desde el final de la sección 6, solo mediciones con T_pav ≥ 0 °C.
- Ninguna decisión se justifica con otros notebooks: lo que se vio allí se vuelve a demostrar aquí, en orden.

## Correcciones pendientes en secciones ya hechas
- Correcciones 1 a 18 hechas.
- Orden de trabajo (original): primero las correcciones 1, 2 y 3 (pueden cambiar resultados de las secciones 11 y 12), después la 4, 5 y 6, después actualizar la sección 13 con lo que haya cambiado, y al final la conclusión final.

1. **Hecha.** Sección 11.2, separación elegida y comprobada con los mismos datos: la regla elegía la separación con los bloques de prueba (invierno y verano), y después se usan esos mismos bloques para concluir que no hay inspección con el puente sano. Corrección: elegir la separación con el entrenamiento sin el episodio (T_pav ≥ 0 °C) y dejar el invierno y el verano solo para comprobarla. Lo mismo para la columna "Separación según 11.2" de la sección 12. Qué cambió:
   - Regla nueva: la separación más corta (1, 4, 6, 8, 12 o 24 h) con la que la recursión en el entrenamiento sin el episodio (T_pav ≥ 0 °C, desde P_0 = 1 %, del 10-11-1997 al 14-07-1998) nunca llega a P_k(D) ≥ 50 %, con la falsa alarma real del verano (resultado principal) y en los dos niveles. Decisión del usuario: solo con la del verano, porque con las cuatro ninguna separación cumplía (con la supuesta al 1 %, la primera medición del entrenamiento, que tiene alarma, ya da 50.02 %).
   - Separación elegida: 6 h (antes 4 h). Con 4 h, el entrenamiento llega a 90.8 % al 5 % el 12-12-1997, justo después del episodio; con 6 h, máximo de 38.7 % al 5 % y 22.8 % al 1 % (Tabla 42). Comprobación en el invierno y el verano de prueba: máximo de 0.023 %, sin inspección (Tabla 43, nueva).
   - Agrupamiento de alarmas (Tabla 44): primero en el entrenamiento (al 5 %, 17.7 % de alarma después de una alarma frente a 6.0 % con 1 h; 12.1 % frente a 6.2 % con 6 h) y los bloques de prueba como comprobación.
   - Figuras 19 y 20: ahora P_k(D) en el entrenamiento por separación.
   - 11.3, 11.4, sección 12 y sección 13 con 6 h. Con daño, P_k(D) llega a 50 % a las 16 h (5 %) y 23 h (1 %) con la falsa alarma del verano (antes, con 4 h, 10 y 14 h).
   - Sección 12: la columna "Separación según 11.2" aplica la regla nueva con el entrenamiento de cada caso (con el episodio, el entrenamiento con el episodio). Da 4 h con 0.1 veces h; 8 h con 10 veces h o ventanas desde las 05:00; 24 h con el episodio; ninguna con P[D] = 5 %, nivel de 10 % o la peor medición. La columna (2) agrega el máximo en el entrenamiento.
   - Desde la Tabla 43, las tablas se renumeran (+1).
2. **Hecha.** Sección 12.2 (b), peor medición de cada ventana: no es comparable, porque usa la falsa alarma de una medición con el peor valor de 4 horas. Corrección: calcular la falsa alarma por ventana con el entrenamiento (fracción de ventanas de 6 h cuya peor medición tiene alarma) y P[A | D] por ventana con el bloque con daño, y repetir el caso con esos valores. Si no se hace, quitar el caso y su limitación. Qué cambió:
   - Falsa alarma por ventana de 6 h (peor medición, regla A): entrenamiento 25.34 % (21.86 a 29.08) al 5 % y 7.71 % (5.68 a 10.17) al 1 %; invierno 14.29 y 4.76 %; verano 16.92 y 7.69 %. P[A | D] por ventana: 121 de 121 (se usa 97.00 %). Se imprimen arriba de la Tabla 50 (sin tabla nueva, para no renumerar).
   - El caso (b) usa la falsa alarma por ventana del entrenamiento y del verano (no hay una supuesta por ventana): P[D | A] = 5.5 % al 5 % y 11.3 % al 1 % (verano); el entrenamiento no pasa de 6.8 y 11.3 %, pero el verano de prueba llega a 93.0 % al 5 %: sigue habiendo inspección con el puente sano al 5 %. La regla de 11.2 daría 4 h (indicativa: la falsa alarma por ventana es de 6 h).
   - Actualizadas la lectura de 12.2, la conclusión de 12.6, la limitación de 13.4 y la investigación futura.
3. **Hecha.** Sección 11, resultado principal. Decisión del usuario: opción A, la falsa alarma real del verano de prueba (6.17 % al 5 %; 3.40 % al 1 %). Agregar al inicio de la sección 11, antes de los resultados, la regla: "el resultado principal de P[D | A] usa la falsa alarma real del bloque de prueba con condiciones parecidas a las del bloque con daño: el verano de prueba (julio y agosto, en calor; el bloque con daño va de 14 a 41.5 °C)".
   - Razones, en dos viñetas: (a) es la falsa alarma que tendría la alarma en las condiciones del daño; (b) es mayor que la de los bloques de prueba juntos, así que P[D | A] queda del lado conservador; las horas frías y de deshielo del invierno bajarían la falsa alarma y harían ver cada alarma más convincente de lo que sería en verano.
   - Desventaja, en una línea: tiene menos horas (324), y su intervalo es más ancho (3.81 a 9.37 % al 5 %).
   - Las otras tres falsas alarmas (supuesta, entrenamiento y bloques de prueba juntos) quedan como sensibilidad.
   - En la sección 12, las tablas que muestran dos falsas alarmas deben mostrar la supuesta y la del verano (no la de los bloques de prueba juntos), y las lecturas y conclusiones de 11 y 12 deben usar el verano como resultado principal.
   - Qué cambió: regla, razones (a) y (b) y desventaja al inicio de la sección 11; las otras tres falsas alarmas pasan a "comparación". Resultado principal: P[D | A] = 14.0 % al 5 % y 22.8 % al 1 % (Tabla 41). Las tablas de la sección 12 muestran la supuesta y la del verano; las lecturas y conclusiones de 11, 12 y 13 usan el verano (por ejemplo, con el episodio P[D | A] sube de 14.0 a 16.9 % al 5 % y de 22.8 a 26.3 % al 1 %; sin el modo 2, 8.2 y 14.4 %).
4. **Hecha.** Sección 11.3, redacción: dice que en la preparación "P_k(D) sube hasta cerca de 2 × 10⁻⁴". Comprobar con los números de la Figura 21 si 2 × 10⁻⁴ es el valor que alcanza o lo que aumenta en esa semana, y corregir la frase. Qué cambió: con 6 h, P_k(D) pasa de cerca de 5 × 10⁻⁸ (04-08-1998 18:00) a 1.8 × 10⁻⁴ (11-08-1998 06:00) en 26 pasos sin medición; como parte de casi cero, 1.8 × 10⁻⁴ es a la vez el valor que alcanza y lo que aumenta.
5. **Hecha.** Sección 13.2, sesgo del modo 2: la frase "una parte de la caída de f_2 podría ser este sesgo" no está demostrada. Reemplazarla por los números ya mostrados: el sesgo del verano baja Θ_2 un 1.3 % (media de 0.987, Tabla 12), y la alarma del modo 2 necesita una caída de 3.11 % al 5 % y de 4.37 % al 1 % (Tabla 31). Es decir, el sesgo solo no hace sonar la alarma, pero acerca el modo 2 a su umbral en cerca de un tercio al 5 %. Qué cambió: frase reemplazada con esos números; como 1.3 de 3.11 es 42 %, se escribió "cerca del 40 % de esa caída al 5 %" y "cerca de un tercio al 1 %" (1.3 de 4.37).
6. **Hecha.** Sección 13.2, autocorrelación y BIC: quitar que el BIC "favorece candidatas con más parámetros", porque no se calcula. Escribir solo lo demostrado: el BIC supone mediciones independientes y la Tabla 19 muestra que las horas están autocorrelacionadas; su efecto en la elección de la distribución no se midió. Qué cambió: la viñeta dice solo eso.
7. **Hecha.** Sección 6.4, orden de la selección (procedimiento del curso, diapositiva 11: bondad de ajuste antes de AIC/BIC). Regla nueva: en cada modo y régimen, entre las candidatas que pasan Anderson–Darling (valor p ≥ 0.05 con una medición cada 24 h, Tabla 20), se elige la de menor BIC; si ninguna pasa, la de menor BIC y se reporta como limitación. Qué cambió:
   - Código de la selección: aplica la regla con los BIC de la 6.2 y los valores p de la 6.3, sin recalcular. La Tabla 21 tiene una columna nueva con las candidatas que pasan Anderson–Darling.
   - T_pav < 0 °C, modo 1: pasa de t de Student (AD p = 0.028) a mezcla de dos normales (AD p = 0.474; π₁ = 0.61, μ₁ = 0.9953, σ₁ = 0.0117, μ₂ = 1.0115, σ₂ = 0.0066). Ahora las seis distribuciones elegidas pasan Anderson–Darling; se quitó la limitación del modo 1 bajo 0 °C en la conclusión de la sección 6 y en "Alcance del análisis".
   - Conclusión de la sección 6: actualizada (régimen bajo 0 °C y candidatas descartadas: la t en dos casos y la mezcla en cuatro).
   - Sección 6.2 sin cambios: con la regla nueva, el BIC total del corte en 0 °C sube 0.2 (de −79 791.7 a −79 791.5) y el del índice de congelamiento solo puede subir o quedar igual (la regla elige dentro de un subconjunto); el corte en 0 °C sigue con el menor BIC, con una diferencia de unos 133.
   - Secciones 7 a 13: solo usan T_pav ≥ 0 °C, cuyas distribuciones no cambian. Todas las salidas (tablas, textos y figuras) son idénticas antes y después; ningún texto repetía la regla vieja.
8. **Hecha.** Nomenclatura de clase en todo el notebook (sin cambiar cálculos): Cholesky $R_Z = L_0 L_0^T$, $Z = L_0 U$, $U = L_0^{-1} Z$ (Ec. 19, Tabla 27 y texto de 8.2); CDF chi-cuadrado $\chi^2_3(\cdot)$ en la Ec. 27; Monte Carlo con la indicadora $I_j$, $K = \sum I_j$, $\hat P_{FA} = K/N$ y $\delta[\hat P_{FA}]$ (Ec. 28, encabezados de la Tabla 30 y lectura de 8.4). Ya seguían la nomenclatura: $\varphi_n$, $\Phi_n$ (no había $\Phi_{Z_iZ_j}$), $F_{\Theta_i}$, $f_{\Theta_i}$, $F_{\Theta_i}^{-1}$, $d^2_{ij}$ y $d^2$. Los números de todas las tablas quedan iguales.
9. **Hecha.** Quitar Clopper–Pearson (no se vio en clase), sin cambiar ningún otro cálculo ni número. Qué cambió:
   - Sección 9 (inicio y 9.1): la regla de elección queda solo con la menor distancia $D_\lambda = |\lambda_{5\%} - 1| + |\lambda_{1\%} - 1|$ en el entrenamiento sin el episodio; se quitó el requisito de que la supuesta quede dentro del intervalo en los bloques de prueba (sus $\lambda$ se muestran solo como comprobación). La Ec. 30 queda como $\hat P_{FA} = k/n$, sin intervalo, y se quitó la frase del intervalo de $\lambda$ (Ec. 31) y la de los intervalos angostos por la autocorrelación.
   - Tabla 32: sin intervalos en P_FA real y $\lambda$ y sin la columna "Se cumple". Figura 17: sin barras de error. Lectura de la Tabla 32 y la Figura 17 con los $\lambda$ en lugar de "se cumple".
   - Sección 9.2: Tablas 33 y 35 sin las columnas "IC 95 %" y "Dentro"; se quitó la frase de la regla dentro/fuera del intervalo y el intervalo de la lectura del modo 3.
   - Sección 9.3: Tabla 36 sin la columna "Casos de prueba donde se cumple (de 4)"; la lectura y la conclusión de la sección 9 dan los $\lambda$ de los bloques de prueba como comprobación.
   - Sección 10: Ec. 32 sin intervalo; Tabla 37 sin intervalos de $P[A \mid D]$ y su lectura sin "(98.0 a 99.7 %)". Sección 10.3, regla nueva: un modo detecta el daño en una etapa si su fracción de horas con alarma en esa etapa es mayor que su fracción en el verano de prueba sano; Tabla 40 sin el intervalo del verano. Todos los "Detecta" siguen en "Sí".
   - Sección 11: Tabla 41 sin la columna "IC 95 %"; se quitó el intervalo de la desventaja del verano y de los bloques de prueba juntos (texto, salida impresa y lectura). $P[A \mid D]$ = 100 % se reemplaza con la binomial (decisión del usuario): el menor $p$ con $p^n$ = 0.025, es decir, $0.025^{1/n}$; da los mismos valores (99.43 % con 641 horas, 97.0 % con 121 ventanas). Función `detection_all_hours` en lugar de `clopper_pearson`.
   - Sección 12: 12.2 (texto, salida impresa y lectura sin intervalos de la falsa alarma por ventana; $P[A \mid D]$ por ventana con $0.025^{1/121}$), 12.3 y 12.4 (misma regla para $P[A \mid D]$ = 100 %), 12.5 (Tablas 56 y 57 sin intervalos).
   - Sección 13: limitación "Bloques de prueba cortos" sin intervalos (la falsa alarma del verano sale de 20 y 11 de 324 horas); se quitó la viñeta de los intervalos en la autocorrelación (13.2); la limitación de la elección de la regla (13.3) ya no usa los casos de prueba ni los intervalos; investigación futura sin intervalos. Se quitó la cita de Clopper y Pearson (1934) de las referencias.
   - Comprobación (salidas del notebook antes y después): cambian solo los títulos y columnas de intervalo de las Tablas 32, 33, 35, 36, 37, 40, 41, 56 y 57, la imagen y el pie de la Figura 17 y dos salidas impresas (11 y 12.2). Todos los valores que quedan son idénticos, la regla elegida sigue siendo la (A) (distancias 0.67, 0.92 y 0.85) y ningún otro número cambió. No se renumeraron tablas, figuras ni ecuaciones.
   - Paper (reliability-paper/): table_10_false_alarm_real.csv (sin intervalos ni "Assumed within the CI"), table_11_detection_by_stage.csv (sin intervalos), table_12_detection_by_mode.csv (sin el intervalo del verano sano, porque lee la Tabla 40), Figura 10 y Figura 15 sin barras de error. Las demás figuras y tablas no cambian.
10. **Hecha.** Quitar la probabilidad de daño nuevo entre ventanas ($h$, no se vio en clase) y poner un piso a la actualización bayesiana recursiva (el posterior de un paso es el prior del siguiente). Qué cambió:
   - Sección 11 (supuestos): se quitó $h$ = 0.01/365. Sección 11.2: se quitaron las ecuaciones de $h_s$ y $P_k^-(D)$. La recursión empieza con $P_0(D) = P[D]$ = 1 %; en cada ventana con medición, Bayes con la nomenclatura de clase (Ec. 34, con alarma: $P[A \mid D]$ y $P[A \mid \bar D] = P_{FA}$; sin alarma: $P[\bar A \mid D] = 1 - P[A \mid D]$ y $P[\bar A \mid \bar D] = 1 - P_{FA}$), y piso $P_k(D) = \max(P_k^*(D), P[D])$ (Ec. 35). Las ventanas sin medición no cambian $P_k(D)$. Ventanas de $s$ horas contadas desde el inicio del monitoreo, con la primera medición; $P[A \mid D]$ = 99.43 % al 5 % (binomial, $0.025^{1/641}$). La ecuación de los modos 1 y 3 pasa de Ec. 37 a Ec. 36.
   - Con el piso, dos pasos seguidos con alarma pasan de 50 % (desde 1 %: 14.0 y 72.4 % al 5 %; 22.8 y 89.6 % al 1 %, con la falsa alarma del verano).
   - **Separación elegida (regla de 11.2 sin cambios):** antes 6 h, ahora **24 h**. Máximo de $P_k(D)$ en el entrenamiento sin el episodio con la falsa alarma del verano, al 5 % / 1 %: 1 h 100 / 89.6 %; 4 h 99.9 / 89.6 %; 6 h 97.7 / 22.8 % (antes 38.7 / 22.8 %); 8 h 72.4 / 22.8 %; 12 h 72.4 / 89.6 %; 24 h 14.0 / 22.8 %. Comprobación en el invierno y el verano de prueba: 0 pasos con alarma, $P_k(D)$ queda en el piso (1 %) (antes, máximo de 0.023 %).
   - **Resultado principal (secuencia verano sano, preparación y daño, falsa alarma del verano):** sin inspección con el puente sano en los dos casos (antes máximo de 0.012 y 0.023 % en el verano; ahora 1 %, 0 de 17 pasos con alarma). Tiempo desde la primera hora del daño hasta $P_k(D)$ ≥ 50 %: antes 16 h (5 %) y 23 h (1 %); ahora **10 h (2 pasos) y 34 h (3 pasos)**. Con las otras falsas alarmas: antes 10 a 16 h y 16 a 23 h; ahora 10 h al 5 % y 10 a 34 h al 1 %. En la preparación $P_k(D)$ ya no cambia (antes subía a 1.8 × 10⁻⁴ por $h$).
   - Tabla 45 (verificación con daño, falsa alarma del verano): antes, con 6 h, 16 y 23 h, y de 3 a 5 h con 1 h y de 34 a 82 h con 24 h; ahora 2 a 10 h al 5 % y 3 a 23 h al 1 % con 1 a 12 h, y 10 y 34 h con 24 h.
   - **Sensibilidad (sección 12, falsa alarma del verano), antes → ahora:**
     - $h$ (0.1 y 10 veces): se quitó (Tabla 48 vieja). Antes daba 4 h y 8 h en la regla de 11.2.
     - $P[D]$ = 0.1 % (también el piso): decisión 16 y 23 h, 6 h → 34 y 58 h, 8 h; sin inspección.
     - $P[D]$ = 5 %: inspección en el entrenamiento y ninguna separación en los dos casos; decisión 16 y 23 h → 10 y 10 h.
     - Nivel de 10 %: inspección y ninguna separación en los dos casos (antes por 38.7 % en el entrenamiento; ahora basta una alarma).
     - Nivel de 90 %: 16 y 28 h, 6 h → 34 y 58 h, 8 h; sin inspección.
     - Inicio de las ventanas: antes 6 inicios (00:00 a 05:00); 6 h salvo 8 h desde las 05:00 (con inspección en el entrenamiento, 72.4 %); decisión 14 a 18 h y 20 a 51 h. Ahora 24 inicios (00:00 a 23:00): 10 sin inspección en el entrenamiento; la regla da 24 h con 7, 8 h con 3, 12 h con 1 y ninguna con 13; desde las 11:00 y las 12:00 también el verano de prueba llega a 72.4 % al 5 %; decisión 0 a 24 h y 25 a 75 h.
     - Peor medición (valores por ventana): falsa alarma por ventana del entrenamiento 25.3 / 7.7 % → 62.1 / 26.1 %, del verano 16.9 / 7.7 % → 41.2 / 23.5 %; $P[A \mid D]$ por ventana 97.0 % ($0.025^{1/121}$) → 88.8 % ($0.025^{1/31}$); $P[D \mid A]$ 5.5 / 11.3 % → 2.1 / 3.7 %; inspección: antes el verano de prueba llegaba a 93.0 % al 5 %, ahora el entrenamiento a 99.3 % al 5 % (verano 4.5 %); decisión 26 / 20 h → 84 / 56 h; regla de 11.2: 4 h en los dos.
     - Episodio: decisión 10 / 34 h en los dos; separación 24 h → ninguna (el entrenamiento con el episodio llega a 98.8 % al 5 % y 92.7 % al 1 %).
     - Sin las dudosas: sin cambio con la del verano (separación 6 h → 24 h, igual que el caso base). Con la supuesta al 1 %, una alarma da 49.997 % y ya no llega a 50 % (decisión 10 → 34 h).
     - Sin el modo 2: separación 6 h → 24 h; decisión 124 / 160 h → 154 / 178 h; sin inspección con el puente sano.
   - Tablas: se quitó la tabla de $h$ (Tabla 48 vieja); las Tablas 49 a 59 pasan a 48 a 58. Figuras 19 a 22 con el eje de $P_k(D)$ desde 0.5 % (el piso es 1 %). Título de 12.2: "ventana de 24 h".
   - Lecturas y conclusiones de 11.2, 11.3, 11.4, 12.1 a 12.6 actualizadas; sección 13: episodio (13.1), modo 2, "$P[D]$ es un supuesto" (antes "$P[D]$ y $h$"), peor medición y separación sensible (13.4); investigación futura: "Estimar $P[D]$" (sin $h$).
   - Las salidas de las secciones 0 a 10 no cambian. El notebook del paper usa solo tablas hasta la 40, así que no cambia; no se editó el documento del paper (Claude Docs).
11. **Hecha.** Quitar la comprobación de los umbrales con la segunda muestra de Monte Carlo, escribir Bayes de 11.1 con la nomenclatura de clase y generar las tablas y la figura de Bayes y sensibilidad del paper. Qué cambió:
   - Sección 8.2: se quitó la frase de la segunda muestra ($N = 10^6$), su ecuación ($K = \sum I_j$, $\hat P_{FA} = K/N$, $\delta[\hat P_{FA}]$, antes Ec. 28) y la viñeta de sus símbolos. Se queda el Monte Carlo con el que se obtiene $k_2$ (la muestra de $k_2$ se toma antes que la que se quitó, así que $k_2$ no cambia). Código: sin `Z_check`.
   - Sección 8.4: la Tabla 30 queda con Regla, $P_{FA}$ supuesta, Nivel, Valor y Cálculo (sin las columnas "P̂_FA por Monte Carlo (%)" y "δ[P̂_FA] (%)"; $k_2$ dice "Monte Carlo (Ec. 26)"); su título ya no menciona la comprobación, y la lectura de las Tablas 30 y 31 ya no la menciona. La Tabla 31 no tenía filas de Monte Carlo y no cambia.
   - Ecuaciones renumeradas: las Ecs. 29 a 36 pasan a 28 a 35 (texto, código y títulos de tablas).
   - Sección 11.1 (Ec. 32): $P[D \mid A] = P[A \mid D]\,P[D] / (P[A \mid D]\,P[D] + P[A \mid \bar D]\,P[\bar D])$, con $P[A \mid \bar D] = P_{FA}$ y $P[\bar D] = 1 - P[D]$.
   - Comprobación (salidas antes y después, ejecución completa): solo cambia la Tabla 30. En las secciones 9 a 13 cambia únicamente el número de ecuación en los títulos de las Tablas 32, 37, 41 y 54 (por la renumeración); todos los valores, tablas, figuras y textos impresos son idénticos.
   - Paper (reliability-paper/): table_08_levels_thresholds.csv sin las columnas de Monte Carlo ($\hat P_{FA}$ y $\delta$ de las tres reglas). Tablas nuevas (sección 4.6, Bayes, y 4.7, sensibilidad), leídas del notebook final y recalculadas en el notebook del paper: Tabla 13 (table_13_one_alarm.csv, $P[D \mid A]$ de una alarma con las cuatro falsas alarmas, Tabla 41), Tabla 14 (table_14_separation_choice.csv, elección de la separación, Tabla 42), Tabla 15 (table_15_recursive_update.csv, resultado de la recursión con 24 h, Tabla 46) y Tabla 16 (table_16_sensitivity_summary.csv, resumen de la sensibilidad con la falsa alarma del verano, Tablas 47 a 49, 52, 53 y 58; los 24 inicios de las ventanas en una fila). Figura nueva: Figura 12 (figure_12_damage_probability, $P_k(D)$ en la secuencia verano sano, preparación y daño, al 5 % y al 1 %, con el nivel de 50 %). Todas las comparaciones coinciden; la peor medición, el episodio, las dudosas y el caso sin el modo 2 se copian sin recalcular. Las demás figuras y tablas del paper no cambian. No se editó el documento del paper (Claude Docs).
12. **Hecha.** Quitar el criterio $P[A \mid D] = 0.025^{1/n}$ (binomial) cuando todas las horas o ventanas con daño tienen alarma, porque no se vio en clase. Ahora $P[A \mid D] = k/n$ siempre; con $P[A \mid D]$ = 1, un paso sin alarma da $P_k^*(D)$ = 0 y el piso regresa $P_k(D)$ a $P[D]$. Qué cambió:
   - Código: se quitó `detection_all_hours` (secciones 11 y 12, y notebook del paper). En `bayes_no_alarm`, si el denominador es 0 (con $P[A \mid D]$ = 1 y $P_{k-1}(D)$ redondeado a 1), se devuelve 0, que es el límite; después aplica el piso.
   - $P[A \mid D]$ al 5 %: 99.43 → 100 % (todo el bloque, con el episodio y sin las dudosas); peor medición por ventana: 88.8 → 100 %. Al 1 % no cambia (99.06 %).
   - $P[D \mid A]$ de una alarma al 5 % (Tabla 41): supuesta 16.73 → 16.81 %, entrenamiento 14.36 → 14.44 %, verano 13.99 → 14.06 %, pruebas juntas 17.84 → 17.92 %. Segunda alarma seguida: 72.4 → 72.6 %.
   - Sensibilidad: $P[D]$ = 0.1 %: 1.587 → 1.596 %; $P[D]$ = 5 %: 45.88 → 46.02 %; episodio: 16.90 → 16.98 %; peor medición: 2.13 / 3.67 → 2.39 / 4.12 %, máximo del entrenamiento al 5 % 99.3 → 98.6 % (sigue la inspección), al 1 % 38.6 → 43.7 % y pruebas 12.6 → 15.4 % (sin inspección).
   - No cambian: separación elegida (24 h), inspecciones con el puente sano, horas hasta la decisión (10 y 34 h y las de todos los casos de sensibilidad) ni la separación que da la regla de 11.2 en cada caso.
   - Lecturas y conclusiones de 11, 12 y 13 actualizadas. Paper: table_13, table_14 y table_16 y Figura 12 regeneradas (mismos tiempos).
   - z24_reliability_final.pdf no se regeneró en esta corrección (el entorno no carga MathJax); regenerarlo con export_pdf.py.
13. **Hecha.** Quitar tres casos del análisis de sensibilidad y $P[A \mid D]$ sin las dudosas de la sección 10. Razones: la peor medición de una ventana y la de la siguiente pueden quedar en horas seguidas (no se cumple la separación $s$); incluir el episodio exige repetir todo el procedimiento con otro conjunto de ajuste; sin las dudosas se quita junto con su cálculo en la sección 10. El criterio de identificación de la sección 1 (MAC ≥ 0.7 en los bloques sanos y sin filtro en el bloque con daño) y la exclusión del episodio de la sección 5.1 no cambian. Qué cambió:
   - Sección 5: se quitaron las dos frases que guardaban la versión con el episodio "para el análisis de sensibilidad" (lectura de la Tabla 11 y conclusión de la sección 5) y el comentario equivalente del código; el cálculo no cambia.
   - Sección 10: se quitó la frase de 10.1 que anunciaba el cálculo con y sin las dudosas, las columnas "Horas sin dudosas", "Con alarma sin dudosas" y "P[A | D] sin dudosas (%)" de la Tabla 37 (y "con y sin las mediciones dudosas" de su título), la viñeta "Sin las dudosas" de la lectura de las Tablas 37 y 38 y la viñeta "Mediciones dudosas" de la conclusión. La Figura 18 sigue marcando las mediciones dudosas.
   - Sección 12.2: ahora "Inicio de las ventanas de 24 h", solo con los 24 inicios (00:00 a 23:00); se quitaron la peor medición, la falsa alarma por ventana, $P[A \mid D]$ por ventana, su salida impresa y sus 4 filas de la Tabla 49. El código de las ventanas ya no tiene la opción de la peor medición.
   - Se quitaron las secciones 12.3 (episodio incluido, Tablas 50 a 52) y 12.4 (sin las dudosas, Tabla 53). Las funciones de la falsa alarma de la unión de modos (Ec. 24 o 35), que se definían en 12.3, pasan a la sección del modo 2.
   - Nueva numeración: 12.5 "Sin el modo 2" → 12.3; 12.6 "Conclusión" → 12.4. Tablas 54 a 58 → 50 a 54 (nivel y umbrales con los modos 1 y 3; falsa alarma real; $P[A \mid D]$ por etapa; regla de 11.2; resultados de Bayes). Las Tablas 1 a 49, las figuras (1 a 22) y las ecuaciones (1 a 35) no cambian de número.
   - Lecturas y conclusiones: 12.4 (sin el episodio, la peor medición ni las dudosas); 13.1 "Criterio de identificación distinto" y "Episodio ... excluido" quedan sin los resultados de esos casos; 13.4 "Peor medición de cada ventana" dice que no se analiza (razón de arriba) y que Bayes usa solo la primera medición de cada ventana; "Separación sensible a los supuestos" sin el episodio (Tablas 47 a 49); modo 2 con sección 12.3 y Tablas 50 a 54. Investigación futura: "Una forma de usar la peor medición de cada ventana que respete la separación $s$".
   - Comprobación (ejecución completa, salidas antes y después): las Tablas 1 a 48 son idénticas (la 37 sin las columnas quitadas), las 96 filas del inicio de las ventanas de la Tabla 49 son idénticas y las tablas del caso sin el modo 2 (antes 54 a 58, ahora 50 a 54) también. Ningún otro resultado cambió. Las imágenes difieren de las de la corrección 12 solo por el entorno de dibujo (las Figuras 1 a 18 y 20 son idénticas a una ejecución anterior en este entorno; la 19, 21 y 22 cambian por la corrección 12).
   - Paper: table_16_sensitivity_summary.csv sin las filas de la peor medición, del episodio y sin las dudosas (también fuera de su celda; el caso sin el modo 2 se lee ahora de la Tabla 54). Tablas 13 a 16 iguales salvo esas filas; todas las comparaciones coinciden. Las figuras del paper no cambian (se restauraron las que cambiaron solo por el entorno).
   - z24_reliability_final.pdf regenerado con export_pdf.py.
14. **Hecha.** Falsa alarma real por hora del día y formato de las fechas. Qué cambió:
   - Sección 12.2, al final (después de la lectura de la Tabla 49): explicación, código, Tabla 50 nueva ("Falsa alarma real de la regla (A) por hora del día en el entrenamiento.") y su lectura. Se usa el entrenamiento sin el episodio con $T_{pav}$ ≥ 0 °C (3257 mediciones, de 124 a 149 por hora), regla (A) con los niveles $c$ de 5 % y 1 %, agrupado por la hora de inicio de la medición. Decisión del usuario: el entrenamiento y no el verano de prueba (de 10 a 16 mediciones por hora; cada alarma cambia la falsa alarma de esa hora entre 6 y 10 puntos). El total da 195 de 3257 (5.99 %) y 48 de 3257 (1.47 %), igual que la Tabla 32; una salida impresa lo comprueba.
   - Resultado: al 5 %, mayor de 07:00 a 12:00 (máxima de 12.90 % a las 11:00; 5.60 % a las 09:00) y menor de 19:00 a 23:00 (mínima de 0.69 % a las 20:00); al 1 %, máxima de 3.82 % a las 04:00 y de 0 a 0.70 % de 19:00 a 23:00. La lectura dice que una posible explicación es el tráfico, que no se puede comprobar porque no hay datos de tráfico.
   - 12.4: viñeta nueva con el patrón por hora (antes de "Sin el modo 2"). Investigación futura: "Analizar si la falsa alarma real depende del tráfico y si las mediciones de la noche dan alarmas más confiables (12.2)."
   - Nueva numeración: Tabla 50 nueva; las tablas del caso sin el modo 2 pasan de 50 a 54 a 51 a 55 (lectura de 12.3 y 13.4). Secciones, figuras (1 a 22), ecuaciones (1 a 35) y Tablas 1 a 49 no cambian.
   - Fechas en formato día-mes-año con guiones en el texto, títulos de tablas y figuras, etiquetas, salidas impresas, valores de tablas (strftime "%d-%m-%Y" y "%d-%m") y comentarios; las fechas que lee pandas (pd.Timestamp) siguen en ISO. Ejes: Figuras 2, 4 y 5 con "%d-%m-%Y" (antes el formato ISO por defecto); Figura 18 con "%d-%m" (el año va en la etiqueta del eje); Figuras 19 y 20 con "%d-%m-%Y" y una marca cada 2 meses (antes "%m.%y"); Figuras 7, 8, 21 y 22 con "%d-%m" (antes "%d.%m"). También las fechas de este archivo.
   - Lista "Limitaciones para la sección 13": sin el episodio incluido, la peor medición como caso analizado ni las dudosas en $P[A \mid D]$; la peor medición queda como "no se analiza porque no respeta la separación s (13.4)".
   - Paper: Tabla 17 nueva (table_17_false_alarm_by_hour.csv, de la Tabla 50), con su celda de comparación (125 valores coinciden); la Tabla 16 lee el caso sin el modo 2 de la Tabla 55; fechas "08-12 al 11-12-1997" con el día en dos cifras.
   - Comprobación (ejecución completa de los dos notebooks, sin errores): las Tablas 1 a 49 del notebook final son idénticas salvo el formato de las fechas, y las del caso sin el modo 2 (antes 50 a 54, ahora 51 a 55) también. Las figuras cambian solo en las fechas de los ejes (2, 4, 5, 7, 8, 18 a 22) y en el título del panel (a) y el pie de la Figura 8; las demás son idénticas. En el paper, las tablas 05 a 16 no cambian y todas las comparaciones coinciden; sus 13 figuras cambiaron solo por el entorno de dibujo (también la Figura 1, que no tiene datos) y se restauraron con git checkout.
   - z24_reliability_final.pdf regenerado con export_pdf.py.
   - Decisiones tomadas sin que se pidieran:
     - Se usan las 3257 mediciones del entrenamiento sin el episodio con $T_{pav}$ ≥ 0 °C, no 3846: 3846 incluye las horas bajo 0 °C, fuera del análisis desde la sección 6, y su total no da la Tabla 32. Por eso el texto dice "unas 136 mediciones por hora", no 160.
     - La tabla va como un párrafo en negrita dentro de 12.2, sin subsección nueva, y el código imprime el total junto a la Tabla 32 para comprobar que coinciden.
     - El pie de la Figura 8 dice "episodio del 08-12 al 11-12-1997" (antes "episodio de diciembre de 1997"). Se dejaron las referencias solo a meses, sin día: "en diciembre de 1997" (5.1) y "julio y agosto" (11).
     - Figuras 19 y 20: una marca cada 2 meses, para que las fechas completas quepan en cada panel (son seis paneles en dos columnas).
     - matplotlib.dates se importa en la primera celda, porque las Figuras 2 y 4 ya lo usan.
     - En la lista de limitaciones también se quitó lo que quedó viejo por las correcciones 9 y 10: los intervalos de Clopper–Pearson, $h$, las ventanas de 6 h y los promedios diarios en Bayes; la decisión sin el modo 2 tarda "de 6 a 7 días" (154 y 178 h).
15. **Hecha.** Notebook solo con los cálculos, con la forma, la voz, los nombres y las ecuaciones del paper (documento "Z24 structural reliability paper" de Claude Docs, leído sin editarlo). Ningún cálculo cambió. Qué se hizo:
   - Todo el markdown en párrafos, en pasado, sin viñetas, listas, negritas ni etiquetas. Antes de cada cálculo, un párrafo dice qué se calcula, para qué y con qué criterio se decide; las lecturas empiezan citando la tabla o figura y dicen lo que muestra y la decisión que sale de ella. La sección 0 es un solo párrafo. El contenido (índice) va como lista numerada de enlaces, a pedido del usuario después de la corrección.
   - Se quitaron: 8.5, la conclusión de 10.4 (la Figura 18, ahora 17, se queda), 11.4, 12.4, la sección 13 y Referencias; la Tabla 28 (correlación de $U$) y la Figura 15 (pares en el espacio $U$), con el cálculo de $U$; la Tabla 29 (dos mediciones de ejemplo); la Tabla 44 (alarma después de una alarma); y el texto que solo explicaba esas tablas.
   - Nombres del paper en el texto, en los títulos de tablas y figuras, en las etiquetas y leyendas y también en los textos de las tablas: conjunto de ajuste (antes entrenamiento), regla (A), (B) y (C), invierno de prueba, verano de prueba, bloque con daño, preparación del daño y "episodio del 08-12 al 11-12-1997" siempre completo. Los nombres de las variables del código y los valores del archivo de entrada no cambian.
   - Ecuaciones con el número y la notación del paper (1 a 33); las que no están en el paper llevan letra (3a, 3b, 8a, 8b y 21a). Se agregaron con su número del paper la Ec. 14 ($P_{ij}$), la Ec. 19 (complemento de la unión) y la Ec. 28 ($D_\lambda$), que antes estaban solo en palabras o en una línea de texto. Se actualizaron los "Ec. N" del texto, de los títulos y de los textos de las tablas y los "Eq. N" de los comentarios.
   - Paper (reliability-paper/paper_figures.ipynb): lecturas `final_table(N)`, referencias a tablas, ecuaciones y secciones del notebook final y claves en español actualizadas. Todas las comparaciones coinciden y los CSV de las tablas 05 a 17 no cambiaron.
   - Comprobación (ejecución completa de los dos notebooks, sin errores): las 52 tablas que se quedan tienen los mismos valores que antes, con su número nuevo; solo cambian los nombres de los textos de las tablas (por ejemplo, "Conjunto de ajuste sin el episodio del 08-12 al 11-12-1997", "Real, conjunto de ajuste", "Separación según 10.2", "Bloque con daño (%)"). Las figuras del notebook final cambian solo en leyendas y etiquetas con los nombres nuevos (2, 3, 5, 6 y las antiguas 17 a 21); las demás son idénticas. Las 13 figuras del paper cambiaron solo por el entorno de dibujo y se restauraron con git checkout.
   - z24_reliability_final.pdf regenerado con export_pdf.py.
   - Equivalencias de numeración (antes → ahora):

     | Secciones | Antes | Ahora |
     | --- | --- | --- |
     | Datos | 1 (datos y MAC) | 1 Datos |
     | Limpieza | 1 (preparación, frecuencias recuperadas, excluidas) | 2 Limpieza de datos |
     | División | 1 (bloques, Figuras 2 y 3) | 3 División de los datos |
     | Modelo y error | 1 (Tabla 6), 2 y 3 | 4 Modelo frecuencia–temperatura y error del modelo Θ |
     | Inspección | 4 y 5 (5.1 a 5.3) | 5 (5.1 a 5.3) |
     | Distribuciones | 6 (6.1 a 6.4 y "Alcance del análisis") | 6 (6.1 a 6.4 y 6.5 Alcance del análisis) |
     | Nataf | 7 (7.1 a 7.3; 7.4) | 7 (7.1 a 7.3); la descomposición de Cholesky pasa a 8.2 |
     | Regla de alarma | 8 (8.1 y 8.2; 8.3 regiones; 8.4 umbrales; 8.5) | 8 (8.1 Regla (A), 8.2 Regla (B), 8.3 Regla (C), 8.4 Umbrales de las reglas); 8.5 quitada |
     | Falsa alarma y detección | 9 (9.1 a 9.3) y 10 (10.1 a 10.4) | 9 (9.1 a 9.3; 10.1 → 9.4, 10.2 → 9.5, 10.3 y 10.4 → 9.6) |
     | Bayes | 11 (11.1 a 11.4) | 10 (10.1 a 10.3); 11.4 quitada |
     | Sensibilidad | 12 (12.1 a 12.4) | 11 (11.1 a 11.3); 12.4 quitada |
     | Limitaciones y Referencias | 13 y Referencias | quitadas |

     | Tablas antes | Tablas ahora |
     | --- | --- |
     | 1 | 2 |
     | 2 | 1 |
     | 3 a 27 | 3 a 27 |
     | 28 y 29 | quitadas |
     | 30 a 43 | 28 a 41 |
     | 44 | quitada |
     | 45 a 55 | 42 a 52 |

     | Figuras antes | Figuras ahora |
     | --- | --- |
     | 1 a 14 | 1 a 14 |
     | 15 | quitada |
     | 16 a 22 | 15 a 21 |

     | Ecuación | Antes | Ahora |
     | --- | --- | --- |
     | $\bar T_w$, $I$, $\Theta$ | 1, 2, 3 | 1, 2, 3 |
     | Media, desviación estándar y CV de $\Theta$ | 4 | 3a |
     | $e_i$ | 5 | 3b |
     | Normal, t de Student, mezcla | 6, 7, 8 | 4, 5, 6 |
     | $\ln L$ | 9 | 7 |
     | BIC (antes AIC y BIC) | 10 | 8 |
     | Kolmogorov–Smirnov, Anderson–Darling | 11, 12 | 8a, 8b |
     | Pearson | 13 | 9 |
     | $z_i$, $\mathbf{R}_Z$ | 14, 15 | 10, 11 |
     | PDF conjunta de Nataf, integral de Nataf | 16, 17 | 13, 12 |
     | $P_{ij}$ | (en palabras) | 14 |
     | $d^2$ | 18 | 15 |
     | Cholesky | 19 | 24 |
     | $g_i$, $P_{FA}$ | 20, 21 | 17, 16 |
     | Unión $A$ | 22 | 18 |
     | Complemento de la unión | — | 19 |
     | $q_i$ | 23 | 21 |
     | $1 - \Phi_3$ | 24 | 20 |
     | $d^2_{ij}$, $\max d^2_{ij}$ | 25, 26 | 22, 23 |
     | $1 - \chi^2_3(k_3)$ | 27 | 25 |
     | Modos independientes | 28 | 21a |
     | $\hat P_{FA}$, $\lambda$ | 29, 30 | 26, 27 |
     | $D_\lambda$ | (en el texto) | 28 |
     | $P[A \mid D]$, Bayes | 31, 32 | 29, 30 |
     | Recursión, límite inferior | 33, 34 | 31, 32 |
     | Dos modos | 35 | 33 |

   - Decisiones tomadas sin que se pidieran:
     - Se leyó el paper en Claude Docs (sin editarlo) para tomar sus títulos, su voz, su notación y el lugar de cada tema.
     - Solo se movieron dos cosas: la tabla del MAC sube a la sección 1 (el paper describe el criterio de MAC en Datos), por lo que las Tablas 1 y 2 intercambian número, y la descomposición de Cholesky (Tabla 27) pasa a la regla (B), donde el paper pone la Ec. 24. La figura de frecuencias frente a $T_{pav}$ se queda en la sección 3, y la tabla del efecto de la temperatura frente al daño (Tabla 6) abre la sección 4.
     - Subsecciones con título propio que el prompt no listaba: 5.1 a 5.3, 6.1 a 6.5, 7.1 a 7.3, 8.4 Umbrales de las reglas, 9.1 a 9.6, 10.1 a 10.3 y 11.1 a 11.3.
     - La Ec. 8 queda solo con el BIC, como en el paper (el AIC se sigue calculando en el código, pero no se usa en ninguna tabla).
     - Los nombres del paper también se aplicaron a los textos y encabezados de las tablas; las claves del notebook del paper se actualizaron para leerlas.
     - Las citas en el texto (Peeters y De Roeck, Stefan, Dempster et al., Efron, Maeck y De Roeck) se mantienen aunque se quitó la sección Referencias.
     - En el texto se habla de "ventanas" (como el paper); las columnas de las tablas siguen diciendo "Pasos".
     - Después de la Figura 17 (menor $z_i$) se dejó un párrafo corto de lectura, como el del paper.
     - "Secciones por hacer" ya no pide la conclusión final.
     - Para revisar: el encabezado de table_06_correlations.csv del paper dice "(Eq. 17)", que era el número del notebook final; en el paper la integral de Nataf es la Ec. 12. No se cambió, porque los CSV no debían cambiar.
16. **Hecha.** Versión en inglés del notebook final en un archivo nuevo, z24_reliability_final_en.ipynb, y su PDF, z24_reliability_final_en.pdf. El notebook en español no se cambió. Qué se hizo:
   - Traducción completa de lo que se lee: markdown, títulos de tablas y figuras, encabezados y textos de las tablas, ejes, leyendas y anotaciones de las figuras y textos impresos. Misma estructura, mismo orden de celdas y misma numeración de secciones, tablas (1 a 52), figuras (1 a 21) y ecuaciones (las mismas `\tag{N}`). Misma forma que la versión en español: párrafos, voz de reporte técnico, fechas día-mes-año con guiones y punto decimal.
   - Términos de la lista pedida y, en las figuras, los de LABELS del paper ("Sc." para las etapas, "Student t", "Mixture of two normals", "Damage preparation (excluded)", "Decision level (50 %)").
   - Las ecuaciones se copiaron tal cual de las celdas en español; dentro de ellas solo se tradujeron "puente sano" (healthy bridge), "con alarma" y "sin alarma" (with alarm, without alarm) y "supuesta" (assumed).
   - Código: solo cambian los textos que se muestran. Las cadenas que el código usa como claves (nombres de las candidatas, de las opciones de falsa alarma, de las etapas, "Sí") se tradujeron igual en todos los lugares donde aparecen, así que la lógica no cambia.
   - Comprobación (ejecución completa, sin errores): las 52 tablas tienen la misma forma que en el notebook en español y los mismos números en cada una de sus 4083 celdas (3287 con números); los 13 textos impresos tienen los mismos números. Las 21 figuras cambian solo en sus textos (todas tienen títulos, ejes o leyendas traducidos).
   - PDF exportado con export_pdf.py sin el código (NO_INPUT = True, pasado al llamar al script, sin editar export_pdf.py): 42 páginas; las ecuaciones se revisaron en el PDF (incluidas las de la regla (A), Nataf y Bayes) y se ven bien.
   - Decisiones tomadas sin que se pidieran:
     - Título: "Reliability of frequency-based alarms on the Z24 bridge", el que el usuario puso en el notebook en español (cambio suyo sin commit, que no se tocó ni se incluyó en el commit).
     - El índice se llama "Contents".
     - Tres textos impresos que ya estaban en inglés se ajustaron a los términos pedidos: "Calibration set without the episode:", "% of the calibration set" y "Chosen spacing:".
     - El PDF en español (export_pdf.py con NO_INPUT = False) sí muestra las celdas de cálculo; el PDF en inglés se exportó sin código, como se pidió.
     - Términos elegidos fuera de la lista: recovered frequency (frecuencia recuperada), doubtful measurement (medición dudosa), filter (filtro de MAC), frost (helada), isolated hour (hora aislada), run (racha), freezing index (índice de congelamiento), thaw (deshielo), cut at 0 °C (corte en 0 °C), regime (régimen), candidate (candidata), goodness of fit (bondad de ajuste), lower and upper tail (cola baja y alta), level $c$ (nivel $c$), threshold (umbral), prior probability (probabilidad a priori), lower bound (límite inferior de la Ec. 32), recursive Bayesian updating y recursive updating (actualización bayesiana recursiva), damage stage (etapa de daño), Sc. (Esc.), lowering of the pier (descenso de la pila), concrete spalling (desprendimiento de hormigón), landslide at an abutment (deslizamiento en un estribo), concrete hinges and anchor heads (rótulas de hormigón y anclajes), prestressing tendons (cables de pretensado), standard normal space (espacio normal estándar), Mahalanobis distance, Std. dev. (Desv. est.), Assumed (model), Real, calibration set, Real, summer test block y Real, test blocks together (las cuatro falsas alarmas, como en FA_ENGLISH del paper), steps (pasos, en las columnas de las tablas; en el texto, windows), Spacing by 10.2 (Separación según 10.2), To the decision (Hasta la decisión), not reached (no llega), unchanged (sin cambio), Decision level 10 % (Nivel 10 %) y Windows from 00:00, first measurement (Ventanas desde las 00:00, primera medición).
     - Se usó "episode of 08-12 to 11-12-1997", de la lista pedida, aunque LABELS del paper dice "Episode 08-12 to 11-12-1997".
     - Para revisar en el notebook en español (no se cambió): el pie de la Figura 9 y el título de la Tabla 51 dicen "sin el episodio" sin la fecha (el nombre quedó partido entre dos líneas del código); el título de la Tabla 1 dice "en el verano sano"; el de la Tabla 37 dice "regla A" sin paréntesis. En la versión en inglés están corregidos.
17. **Hecha.** Probabilidades de la actualización recursiva con corchetes, como en el paper: $P_k[D]$, $P_k^*[D]$, $P_{k-1}[D]$, $P_{k-1}[\bar{D}]$ y $P_0[D]$ (antes con paréntesis). Las demás probabilidades de eventos ya estaban con corchetes ($P[D]$, $P[A \mid D]$, $P[D \mid A]$). No cambiaron los paréntesis de las funciones ($\Phi(c)$, $\Phi^{-1}(p)$, $F_{\Theta_i}(\theta)$, $\varphi(z)$, $f(\theta)$, $\max(\cdot)$) ni ningún cálculo. Qué se cambió:
   - z24_reliability_final.ipynb y z24_reliability_final_en.ipynb (la misma notación en las dos): markdown de 10.2, 10.3, 11 y 11.1 (Ecs. 31 y 32 y su texto); títulos y encabezados de las Tablas 40 a 46 y 52 (por ejemplo, "Máx. P_k[D], ..." y "Max. P_k[D], ..."); ejes de las Figuras 18 a 21 y sus pies.
   - reliability-paper/paper_figures.ipynb: markdown de "Bayes y actualización recursiva", de las Tablas 14 a 16 y de la Figura 12, diccionario LABELS ("$P_k[D]$ (%)" y "$P_k[D]$, $P_{FA}$ = ... %"), encabezados de las Tablas 14 y 15, textos impresos y las claves con que lee las tablas del notebook final.
   - Se volvieron a correr los tres notebooks completos, porque en los tres cambiaron textos que salen del código (títulos y encabezados de tablas, ejes y leyendas de figuras e impresos). Sin errores.
   - Comprobación: en las dos versiones del notebook final, las 52 tablas tienen los mismos valores que antes; cambiaron solo los textos de las Tablas 40 a 46 y 52, y las imágenes de las Figuras 18 a 21 (solo por el eje $P_k[D]$). La versión en inglés tiene los mismos números que la española en las 4083 celdas de sus tablas y en sus 13 impresos. En el paper, todas las comparaciones coinciden; table_14_separation_choice.csv y table_15_recursive_update.csv cambiaron solo en sus encabezados ("Highest P_k[D], ...", "Steps to P_k[D] ≥ 50 %", "Hours to P_k[D] ≥ 50 %"), y los demás CSV no cambiaron. De las figuras del paper solo cambió la Figura 12 (eje $P_k[D]$); las demás cambiaron solo por el entorno de dibujo y se restauraron con git checkout.
   - z24_reliability_final.pdf (66 páginas, con código, como antes) y z24_reliability_final_en.pdf (42 páginas, sin código) regenerados con export_pdf.py; las Ecs. 31 y 32 y el texto con $P_k[D]$ se revisaron en los dos y se ven bien.
   - Después de la corrección 17, a pedido del usuario: z24_reliability_final_en.pdf se volvió a exportar con la misma configuración que el PDF en español (NO_INPUT = False). Muestra las celdas de cálculo y oculta solo las celdas con la etiqueta hide-input, que generan tablas y figuras (58 celdas de código visibles y 65 ocultas, igual que en español). Ahora tiene 66 páginas. En las correcciones 16 y 17 se había exportado sin ninguna celda de código, por la indicación "sin código" del prompt de la corrección 16, y eso no era lo que se quería.
   - Decisiones tomadas sin que se pidieran:
     - En el código solo se cambiaron las cadenas que se muestran; los comentarios y docstrings conservan $P_k(D)$, porque no se muestran ni estaban en la lista de lugares del cambio.
     - El commit incluye el cambio del título del notebook en español a "Reliability of frequency-based alarms on the Z24 bridge" que el usuario había hecho sin commit, porque el archivo se tenía que guardar con la notación nueva.
18. **Hecha.** PDF del notebook en inglés con el formato del paper, para unirlo al final como Apéndice A (el paper tiene 39 páginas). Qué se cambió:
   - export_pdf.py: nuevo modo `--paper` (PAPER_FORMAT): tamaño Letter, márgenes de 2.5 cm, texto y títulos en Times New Roman 11 pt negro, títulos en negrita, pies de tablas y figuras en Times New Roman 10 pt, código y salidas de texto en Consolas 8.5 pt, MathJax sin cambios. Pie de página del paper ("CIV E 779 Structural Reliability – Final Project Report – University of Alberta" a la izquierda y el número a la derecha, Times New Roman 9 pt), sin el formato "n / total". Chrome siempre numera desde 1, así que el PDF se genera sin pie y luego el pie se estampa con pypdf + reportlab. Opciones nuevas: `--start-page` (por defecto 1) y `--title-above` (línea encima del título, solo en el PDF). Sin `--paper`, el script exporta igual que antes.
   - Comentarios y docstrings del código: P_k(D), P_0(D) → P_k[D], P_0[D] en los dos notebooks; en el notebook en inglés, "training block" / "in the training" → "calibration set". TRAIN_BLOCK, su valor, la lógica y los textos que se muestran no cambiaron. Los notebooks no se volvieron a correr: las salidas son las mismas.
   - z24_reliability_final_en.pdf: `python export_pdf.py z24_reliability_final_en.ipynb --paper --start-page 40 --title-above "Appendix A. Calculation notebook"`. 83 páginas, de la 40 a la 122.
   - z24_reliability_final.pdf: `python export_pdf.py z24_reliability_final.ipynb --paper`. 84 páginas, de la 1 a la 84, sin la línea del apéndice.
   - Comprobación (los dos PDF): todas las páginas son Letter (612 × 792 pt); el pie de cada página tiene el texto y el número correctos; ningún texto, imagen o tabla pasa del margen derecho (las líneas largas de código siguen en la línea de abajo) y ninguna tabla perdió columnas; no aparece "P_k(D)" (pdftotext).
- La corrección 1 cambió resultados y la sección 13 ya se actualizó con ellos (incluida una limitación nueva en 13.4, "Separación sensible a los supuestos"); si la corrección 2 cambia algo, hay que repetirlo.

## Secciones por hacer
- Ninguna. Desde la corrección 15 el notebook termina con el último cálculo (caso sin el modo 2), sin conclusión final, sin la sección 13 y sin Referencias.

## Por revisar
- Decisiones tomadas sin que se pidieran:
  - Sección 6, Tabla 17: columna "Diferencia con el menor" del BIC total, para leer directamente la diferencia de 133.
  - Sección 6, Tabla 18: además de la autocorrelación con 1 h, la de la submuestra de una medición por día, como evidencia de que submuestrear reduce la autocorrelación.
  - Sección 7.1: Ec. 13 con la fórmula del coeficiente de correlación, como concepto de clase.
  - Sección 10: los nombres y descripciones de las cinco etapas de daño se escriben en el texto, para que el lector sepa qué daño hay en cada una.
  - Sección 10.2: el tiempo hasta la alarma se mide hasta la hora en que se completa la racha (no hasta su inicio), y dos mediciones son seguidas si están a menos de 1.5 h (igual que en la sección 5).
  - Sección 10.2 y 10.3: se usan todas las mediciones con daño (también las dudosas); el efecto de las dudosas se muestra solo en 10.1, como se pidió.
  - Sección 10: las Tablas 37, 38 y 40 agregan las filas "Todo el bloque" y "Sin la primera etapa" además de las etapas.
  - Sección 8.3: la Tabla 29 aplica las tres reglas a dos mediciones de ejemplo, z = (−3, 0, 0) y z = (+3, 0, 0), para demostrar con números qué regla suena cuando las frecuencias suben.
  - Sección 8.3, Figura 16: para la regla (C), la región en el plano de cada par se dibuja con el tercer modo en z = 0, porque la región real es un elipsoide en tres dimensiones.
  - Sección 8.4: k_2 se calcula con una muestra de Monte Carlo y los tres niveles se comprueban con una segunda muestra (misma semilla 42, números siguientes), para que la comprobación no use los mismos números que el cálculo.
  - Sección 8: se quitaron los límites del sistema en serie (antes Ec. 27) y la figura de las PDF con los umbrales, porque la nueva estructura de la sección no los incluye.
  - Sección 9, paso (2) de la elección: "más cercana a la supuesta" se mide como la suma de |λ − 1| en los dos niveles, y "se sostiene en los bloques de prueba" como el número de casos (2 bloques × 2 niveles) con la supuesta dentro del intervalo.
  - Sección 9.2: Tabla 34 con la cola alta de cada modo (z_i ≥ −c), porque las reglas (B) y (C) también suenan con valores altos y hace falta para explicar su falsa alarma.
  - Datos de entrada: el archivo de frecuencias de reliability-final-data/ tiene columnas nuevas con la frecuencia y el MAC de los picos excluidos (other_mode_value_f1 a f3 y other_mode_mac_f1 a f3), porque hacen falta para demostrar la exclusión en la sección 1.
  - Sección 10.4: la conclusión advierte que la caída de f_2 en la preparación (4.8 %, Tabla 1) supera la caída que hace sonar la alarma del modo 2, porque es evidencia ya mostrada que afecta la lectura de la detección.
- Auditoría (Parte 1, secciones 0 a 10): casos encontrados y corrección.
  - Sección 1 (otro notebook): la exclusión de los picos de otro modo (32) y la marca de dudosas (48) se justificaban con z24_reliability_input_data.ipynb. Corrección: nueva Tabla 3, que muestra por modo y etapa la mediana y la desviación estándar de las frecuencias identificadas con el filtro, las recuperadas por encima y por debajo de 3 desviaciones estándar, las excluidas (coinciden con las de "por encima") y las de MAC < 0.5; la regla se escribe antes de la tabla y se quitó la referencia al otro notebook.
  - Sección 1 (nada mostrado antes): la regla de exclusión usaba "el daño baja las frecuencias" antes de mostrarlo (la Tabla 6 y la Figura 2 vienen después). Corrección: la Tabla 3 incluye la mediana del verano sano, y todas las etapas quedan por debajo.
  - Sección 5.2 (nada mostrado): "las rachas de 3 horas o más ocurren todas en una helada o al día siguiente" no se mostraba. Corrección: la Tabla 14 da el inicio de esas rachas (05-02 y 07-02-1998), dentro de la helada del 30-01 al 11-02-1998 de la Tabla 11.
  - Sección 5.3 (literatura sin datos): el corte en 0 °C se apoyaba solo en Peeters y De Roeck (2001). Corrección: se apoya en las Figuras 3 y 9; la cita queda como apoyo.
  - Sección 6.2 (sección posterior): el único criterio para los tres modos se justificaba con Nataf (sección 7). Corrección: se justifica porque cada medición tiene los tres modos a la vez y deben quedar en el mismo régimen.
  - Sección 6.3 (sección posterior): la ampliación del 5 % inferior se justificaba con la alarma (sección 8). Corrección: se justifica con la sección 1 (el daño baja las frecuencias).
  - Sección 8 (decisión sin demostración): la regla de alarma (umbrales por modo) se suponía. Corrección: tres reglas candidatas (secciones 8.2 a 8.4) y elección en 9.3, con una regla escrita antes y solo con el puente sano.
  - Sección 10 (otro notebook): las fechas de las etapas se tomaban de z24_modal_distributions.ipynb. Corrección: se definen en la sección 1 como fechas de los ensayos de daño progresivo del Z24 (dato de entrada).
  - Se mantienen como dato de entrada: la Tabla 7 (descripción de la red del proyecto de Machine Learning, el modelo dado) y las citas de Peeters y De Roeck (2001) y Stefan (1891) en la sección 2, que explican las entradas de ese modelo.
- Dato de la sección 8 para la discusión: la correlación entre modos casi no cambia los umbrales (0.0003 o menos frente a suponer independencia), porque las correlaciones ρ_Z son pequeñas (0.14 a 0.21).
- Resultados de la sección 9 que afectan las secciones 10 a 13:
  - Se eligió la regla (A), umbrales por modo: es la única que suena solo cuando las frecuencias bajan, y también la de λ más cercano a 1 en el entrenamiento (distancia 0.67, frente a 0.92 de B y 0.85 de C). Las falsas alarmas reales de abajo son las de la regla (A).
  - La falsa alarma real depende del bloque y del nivel: λ = 1.20 y 1.47 en el entrenamiento, 0.50 y 0.84 en el invierno de prueba, y 1.23 y 3.40 en el verano de prueba (5 % y 1 %).
  - Sección 10: en el verano de prueba, el modo 1 suena en el 2.47 % de las horas al 1 % (supuesta 0.34 %). El bloque con daño también es de calor, así que parte de sus alarmas del modo 1 podrían no deberse al daño; conviene ver la detección por modo.
  - Al 1 %, la falsa alarma real se aleja más de la supuesta (λ hasta 3.40): el nivel de 1 % es menos confiable que el de 5 %.
- Resultados de la sección 10 que afectan las secciones 11 a 13:
  - Con la regla (A), P[A | D] es 100 % al 5 % y 99.1 % al 1 % (de 96.6 a 100 % por etapa; 100 % sin la primera etapa): en Bayes, P[A | D] queda cerca de 1, así que P[D | A] dependerá sobre todo de la falsa alarma y del prior.
  - Al 1 %, las reglas (B) y (C) detectan menos que (A) en la primera etapa (82.5 y 81.9 % contra 96.6 %).
  - El modo 2 aporta casi toda la detección (99.7 % de las horas al 5 %; 99.6 % sin la primera etapa), pero f_2 ya había bajado 4.8 % en la preparación del daño (Tabla 1), más que la caída que hace sonar su alarma (3.11 % al 5 % y 4.37 % al 1 %). La sensibilidad sin el modo 2 ya se hizo en 12.5.
  - Las mediciones dudosas casi no cambian la detección (99.0 % sin ellas al 1 %); la sensibilidad con y sin ellas ya se hizo en 12.4.
  - El modo 1 suena en el verano sano más de lo supuesto (4.0 % al 5 % y 2.5 % al 1 %), aunque con daño queda muy por encima (33 a 93 % por etapa al 5 %).
- Decisiones tomadas sin que se pidieran (correcciones de símbolos, regla (a), referencias y título de la sección 9):
  - Sección 1: la fuente de los datos se cita también en el texto (Peeters y De Roeck, 2001; Maeck y De Roeck, 2003), no solo en Referencias, para que el lector vea de dónde salen los datos donde se presentan.
  - Referencias: los datos se citan como "KU Leuven, grupo de Mecánica Estructural. Monitoreo ambiental (EMS) del puente Z24, del 10-11-1997 al 10-09-1998. Datos del benchmark del Z24", sin URL ni fecha de acceso, porque no se encontró una publicación propia del conjunto EMS; Maeck y De Roeck (2003) describe el benchmark del Z24 y Peeters y De Roeck (2001), el monitoreo de un año.
  - Sección 7.3: la conclusión dice "(a) se cumple, por Anderson–Darling", para que quede claro qué criterio decide.
- Citas: las cuatro nuevas se confirmaron (revista, volumen y páginas): Maeck y De Roeck (2003), MSSP 17(1), 127–131 (confirmada con registros bibliográficos y trabajos que la citan, no con el texto completo); Dempster, Laird y Rubin (1977), JRSS B 39(1), 1–38; Efron (1979), Annals of Statistics 7(1), 1–26; Clopper y Pearson (1934), Biometrika 26(4), 404–413. No quedó ninguna sin confirmar.
- Decisiones tomadas sin que se pidieran (sección 11):
  - Razón del prior de 1 %: un valor bajo, porque el puente empieza a monitorearse en servicio, sin daño conocido; el prompt pedía escribir cada supuesto con su razón.
  - P[A | D] al 1 % es 99.06 % (635 de 641), el valor medido, porque no es 100 %; el límite inferior de Clopper–Pearson solo se usa al 5 %, donde vale 100 %.
  - En los pasos sin medición solo se aplica el paso 1 de la actualización, porque no hay observación con qué hacer Bayes.
- Decisiones tomadas sin que se pidieran (separación entre mediciones, 11.2 a 11.4):
  - La actualización se escribe por paso k (P_k), no por día (P_d), y las ecuaciones de la recursión pasan a 11.2 (Ecs. 35 y 36), porque 11.2 ya las usa para probar las separaciones; la Ec. 34 es ahora h_s.
  - En el invierno de prueba, las horas con T_pav < 0 °C cuentan como pasos sin medición, porque quedan fuera del análisis desde la sección 6.
  - El máximo de P_k(D) se toma después de cada paso (no incluye el valor inicial P_0 = 1 %), porque interesa si las mediciones llevan a inspeccionar.
  - El tiempo hasta la decisión se cuenta desde la primera hora del daño (11-08-1998 14:00), igual que en la sección 10; los pasos se cuentan desde la ventana que contiene esa hora.
  - La verificación con daño de 11.2 usa la misma secuencia de 11.3 (verano, preparación sin mediciones y daño, desde P_0 = 1 %), para que sus números coincidan con los de 11.3.
  - En la Tabla 44, "paso anterior con alarma" es la ventana inmediatamente anterior, con medición y con alarma; en la comprobación se juntan los dos bloques sanos de prueba para tener más pares.
  - En las Tablas 42 y 43, las cuatro falsas alarmas van como columnas (una fila por separación o bloque y nivel), para que las tablas no ocupen varias páginas.
  - Las Figuras 19 y 20 (una por nivel) muestran el entrenamiento con un panel por separación; la falsa alarma del verano va en línea gruesa, encima de las demás.
- Resultados de la sección 11 que afectan las secciones 12 y 13:
  - Separación elegida en 11.2: 6 h (con 1 y 4 h, el entrenamiento llega a 100 y 90.8 % sin daño). La sensibilidad con otra medición del día quedó cubierta por las separaciones de 1 a 24 h, y la del peor valor de cada ventana se hizo en 12.2 (b).
  - Con 6 h y daño, P_k(D) llega a 50 % entre 10 y 23 h después de la primera hora del daño (16 y 23 h con la falsa alarma del verano); la falsa alarma usada cambia la decisión en un solo paso, porque P[A | D] es casi 1.
  - P[D | A] de una sola alarma sí depende mucho de la falsa alarma al 1 % (de 22.8 a 50.0 %).
- Decisiones tomadas sin que se pidieran (sección 12):
  - La columna "Separación según 11.2" aplica la misma regla de 11.2 (entrenamiento, falsa alarma real del verano). La columna "Inspección" de cada fila revisa el entrenamiento y los dos bloques sanos de prueba con la falsa alarma de esa fila; por eso, con la supuesta, el caso base dice "Sí" (el entrenamiento llega a 54.3 % al 5 %).
  - En 12.2 (a), las ventanas empiezan a las 00:00 y a cada hora hasta las 05:00 (todos los inicios posibles con 6 h; antes, de 00:00 a 03:00 con 4 h).
  - Con las ventanas que no empiezan a las 00:00, las horas anteriores al inicio de la primera ventana de cada bloque no se usan, porque no forman una ventana completa.
  - En 12.3, la falsa alarma real del entrenamiento con el episodio se mide en el entrenamiento con el episodio (3290 horas con T_pav ≥ 0 °C), el mismo con que se ajustó; R_Z también se recalcula con el episodio.
  - En 12.3, las Tablas 51 y 52 comparan parámetros, umbrales y falsas alarmas sin y con el episodio en la misma fila, para leer el cambio directamente.
  - En 12.5, la regla de 11.2 con dos modos usa la falsa alarma real del verano recalculada con dos modos.
  - En 12.2 (b), la lectura explica por qué la peor medición lleva a inspeccionar (la falsa alarma de una ventana es mayor que la de una medición) y dice que no se calculó una falsa alarma por ventana.
- Resultados de la sección 12 que afectan la sección 13:
  - Con 6 h y la falsa alarma del verano, llevan a inspeccionar con el puente sano: en los bloques de prueba, solo la peor medición de cada ventana; en el entrenamiento, además, P[D] = 5 %, 10 veces h, nivel de 10 %, ventanas desde las 05:00 y el episodio.
  - Sin el modo 2, la detección baja a 76.3 % (5 %) y 51.3 % (1 %), y la decisión llega 124 h (5 %) y 160 h (1 %) después del inicio del daño con la falsa alarma del verano.
- Decisiones tomadas sin que se pidieran (sección 13):
  - No entran "Horas aisladas" ni "Actualización con la primera medición de cada ventana" de la lista de abajo, porque no están en la agrupación pedida; la segunda queda cubierta por "Bloques de prueba cortos" y "Peor medición de cada ventana".
  - Una frase de entrada en la sección 13 dice cómo se lee cada viñeta (qué es, dónde se muestra y efecto).
  - Cada viñeta de "Investigación futura" indica entre paréntesis la subsección de la que sale, para mostrar que sale de una limitación.
  - "Investigación futura" agrega, además de los ejemplos pedidos, un criterio de identificación igual en todos los bloques, bloques de prueba más largos, un modelo de temperatura sin el sesgo del verano, marginales y pruebas que consideren la cola extrema y la autocorrelación, y una falsa alarma por ventana: cada una sale de una limitación de 13.1 a 13.4.
  - En 13.2, el efecto del sesgo del modo 2 se escribe como "una parte de la caída de f_2 podría ser este sesgo", porque el bloque con daño también es de calor; no se calculó cuánto.
  - En 13.2, el efecto de la autocorrelación en el BIC (favorece candidatas con más parámetros) viene de la lista de abajo; el notebook muestra la autocorrelación (Tabla 19) y el BIC con todas las horas (Tablas 17 y 18), pero no calcula ese efecto.
  - En 13.4, la detección sin el modo 2 se redondea a 76 y 51 % (como en 12.6).
  - En "Secciones por hacer", la conclusión final dice que se hace después de las correcciones 1 a 6 y de actualizar la sección 13 (antes, "puntos 1 a 4"), para que coincida con el orden de trabajo.

## Limitaciones para la sección 13
- Temperaturas bajo 0 °C fuera del análisis: la red predice con menos precisión y no hay datos con daño en esa zona; tema de investigación futura.
- Criterio de identificación distinto: MAC ≥ 0.7 en los bloques sanos y sin filtro de MAC en el bloque con daño; 70 de 134 frecuencias recuperadas del modo 3 tienen MAC < 0.5 (48 mediciones dudosas).
- Episodio del 08-12 al 11-12-1997 excluido del ajuste: causa desconocida; la alarma no queda calibrada para eventos así.
- Verano de prueba: sesgo de la red en el modo 2: baja Θ_2 un 1.3 % (media de 0.987, Tabla 12), y la alarma del modo 2 necesita una caída de 3.11 % al 5 % y de 4.37 % al 1 % (Tabla 31); el sesgo solo no hace sonar la alarma, pero acerca el modo 2 a su umbral en cerca de un tercio al 5 %.
- Horas aisladas: se mantienen en el ajuste.
- Nataf subestima la frecuencia de modos bajos a la vez (cola baja conjunta).
- Autocorrelación horaria: afecta las pruebas de bondad de ajuste; el BIC supone mediciones independientes y la Tabla 19 muestra que las horas están autocorrelacionadas; su efecto en la elección de la distribución no se midió.
- La cola más extrema (θ de 0.91 a 0.95) queda por debajo de todas las candidatas: incertidumbre en umbrales muy exigentes.
- Incertidumbre del modelo de distribución: la falsa alarma supuesta puede diferir de la real.
- Falsa alarma real mayor que la supuesta en el entrenamiento (λ = 1.20 al 5 % y 1.47 al 1 %) y en el verano de prueba al 1 % (λ = 3.40): las marginales no describen bien la cola baja (modo 3 en el entrenamiento, modo 1 en el verano de prueba).
- Bloques de prueba cortos (238 y 324 horas con T_pav ≥ 0 °C): la falsa alarma real del verano sale de 20 y 11 de 324 horas; cada hora con alarma la cambia en 0.31 puntos.
- Detección del modo 2 mezclada con el cambio de la preparación del daño: f_2 bajó 4.8 % antes del primer descenso de la pila, más que la caída que hace sonar su alarma; la detección inmediata no se puede atribuir solo al daño.
- Efecto del calor en el modo 1: en el verano sano suena más de lo supuesto (4.0 % y 2.5 %); parte de sus alarmas con daño podría deberse a la temperatura, aunque con daño suena mucho más (33 a 93 % por etapa al 5 %).
- El daño de los ensayos del Z24 es grande frente a los umbrales (detección cercana al 100 %): el análisis no mide la capacidad de detectar daños pequeños; la etapa más difícil es la primera (96.6 % al 1 %).
- Elección de la regla de alarma con pocos casos de prueba: 2 bloques × 2 niveles; la regla (A) se elige sobre todo porque es la única que suena solo cuando las frecuencias bajan.
- Actualización con la primera medición de cada ventana de 24 h: no usa las demás horas de la ventana, y la separación elegida con el entrenamiento cambia con P[D], el nivel de decisión y el inicio de las ventanas.
- Supuestos de Bayes sin base en los datos: el prior P[D] es lo que más cambia P[D | A] de una alarma (de 1.6 a 60.6 % entre 0.1 y 5 % con la falsa alarma del verano), y P[D] no se puede estimar con los datos del Z24.
- Sin el modo 2, la detección baja a 76.3 % y 51.3 % y la decisión tarda de 6 a 7 días; con estos datos no se puede separar en el modo 2 el efecto de la preparación del efecto del daño, porque no hay mediciones con daño sin la preparación previa.
- Peor medición de cada ventana: no se analiza porque no respeta la separación s (13.4).
