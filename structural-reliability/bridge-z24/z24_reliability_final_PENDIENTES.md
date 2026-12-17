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
- Correcciones 1 a 9 hechas; queda la conclusión final (ver "Secciones por hacer").
- Orden de trabajo (original): primero las correcciones 1, 2 y 3 (pueden cambiar resultados de las secciones 11 y 12), después la 4, 5 y 6, después actualizar la sección 13 con lo que haya cambiado, y al final la conclusión final.

1. **Hecha.** Sección 11.2, separación elegida y comprobada con los mismos datos: la regla elegía la separación con los bloques de prueba (invierno y verano), y después se usan esos mismos bloques para concluir que no hay inspección con el puente sano. Corrección: elegir la separación con el entrenamiento sin el episodio (T_pav ≥ 0 °C) y dejar el invierno y el verano solo para comprobarla. Lo mismo para la columna "Separación según 11.2" de la sección 12. Qué cambió:
   - Regla nueva: la separación más corta (1, 4, 6, 8, 12 o 24 h) con la que la recursión en el entrenamiento sin el episodio (T_pav ≥ 0 °C, desde P_0 = 1 %, del 10.11.1997 al 14.07.1998) nunca llega a P_k(D) ≥ 50 %, con la falsa alarma real del verano (resultado principal) y en los dos niveles. Decisión del usuario: solo con la del verano, porque con las cuatro ninguna separación cumplía (con la supuesta al 1 %, la primera medición del entrenamiento, que tiene alarma, ya da 50.02 %).
   - Separación elegida: 6 h (antes 4 h). Con 4 h, el entrenamiento llega a 90.8 % al 5 % el 12.12.1997, justo después del episodio; con 6 h, máximo de 38.7 % al 5 % y 22.8 % al 1 % (Tabla 42). Comprobación en el invierno y el verano de prueba: máximo de 0.023 %, sin inspección (Tabla 43, nueva).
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
4. **Hecha.** Sección 11.3, redacción: dice que en la preparación "P_k(D) sube hasta cerca de 2 × 10⁻⁴". Comprobar con los números de la Figura 21 si 2 × 10⁻⁴ es el valor que alcanza o lo que aumenta en esa semana, y corregir la frase. Qué cambió: con 6 h, P_k(D) pasa de cerca de 5 × 10⁻⁸ (04.08.1998 18:00) a 1.8 × 10⁻⁴ (11.08.1998 06:00) en 26 pasos sin medición; como parte de casi cero, 1.8 × 10⁻⁴ es a la vez el valor que alcanza y lo que aumenta.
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
- La corrección 1 cambió resultados y la sección 13 ya se actualizó con ellos (incluida una limitación nueva en 13.4, "Separación sensible a los supuestos"); si la corrección 2 cambia algo, hay que repetirlo.

## Secciones por hacer
- Conclusión final: responder la pregunta de la sección 0, P[D | A], con la falsa alarma real del verano de prueba (corrección 3) y los rangos de la sensibilidad. Se hace después de resolver las correcciones 1 a 6 y actualizar la sección 13 (ver el orden de trabajo).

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
  - Sección 5.2 (nada mostrado): "las rachas de 3 horas o más ocurren todas en una helada o al día siguiente" no se mostraba. Corrección: la Tabla 14 da el inicio de esas rachas (05.02 y 07.02.1998), dentro de la helada del 30.01 al 11.02.1998 de la Tabla 11.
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
  - Referencias: los datos se citan como "KU Leuven, grupo de Mecánica Estructural. Monitoreo ambiental (EMS) del puente Z24, del 10.11.1997 al 10.09.1998. Datos del benchmark del Z24", sin URL ni fecha de acceso, porque no se encontró una publicación propia del conjunto EMS; Maeck y De Roeck (2003) describe el benchmark del Z24 y Peeters y De Roeck (2001), el monitoreo de un año.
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
  - El tiempo hasta la decisión se cuenta desde la primera hora del daño (11.08.1998 14:00), igual que en la sección 10; los pasos se cuentan desde la ventana que contiene esa hora.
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
- Episodio del 8 al 11.12.1997 excluido del ajuste: causa desconocida; la alarma no queda calibrada para eventos así.
- Verano de prueba: sesgo de la red en el modo 2: baja Θ_2 un 1.3 % (media de 0.987, Tabla 12), y la alarma del modo 2 necesita una caída de 3.11 % al 5 % y de 4.37 % al 1 % (Tabla 31); el sesgo solo no hace sonar la alarma, pero acerca el modo 2 a su umbral en cerca de un tercio al 5 %.
- Horas aisladas: se mantienen; su efecto se trata con los promedios diarios en Bayes.
- Nataf subestima la frecuencia de modos bajos a la vez (cola baja conjunta).
- Autocorrelación horaria: afecta las pruebas de bondad de ajuste y los intervalos; el BIC supone mediciones independientes y la Tabla 19 muestra que las horas están autocorrelacionadas; su efecto en la elección de la distribución no se midió.
- La cola más extrema (θ de 0.91 a 0.95) queda por debajo de todas las candidatas: incertidumbre en umbrales muy exigentes.
- Incertidumbre del modelo de distribución: la falsa alarma supuesta puede diferir de la real.
- Falsa alarma real mayor que la supuesta en el entrenamiento (λ = 1.20 al 5 % y 1.47 al 1 %) y en el verano de prueba al 1 % (λ = 3.40): las marginales no describen bien la cola baja (modo 3 en el entrenamiento, modo 1 en el verano de prueba).
- Bloques de prueba cortos (238 y 324 horas con T_pav ≥ 0 °C): intervalos de Clopper–Pearson anchos, y además más angostos de lo que deberían por la autocorrelación.
- Detección del modo 2 mezclada con el cambio de la preparación del daño: f_2 bajó 4.8 % antes del primer descenso de la pila, más que la caída que hace sonar su alarma; la detección inmediata no se puede atribuir solo al daño.
- Efecto del calor en el modo 1: en el verano sano suena más de lo supuesto (4.0 % y 2.5 %); parte de sus alarmas con daño podría deberse a la temperatura, aunque con daño suena mucho más (33 a 93 % por etapa al 5 %).
- El daño de los ensayos del Z24 es grande frente a los umbrales (detección cercana al 100 %): el análisis no mide la capacidad de detectar daños pequeños; la etapa más difícil es la primera (96.6 % al 1 %).
- Elección de la regla de alarma con pocos casos de prueba: 2 bloques × 2 niveles, con intervalos anchos (238 y 324 horas); la regla (A) se elige sobre todo porque es la única que suena solo cuando las frecuencias bajan.
- Actualización con la primera medición de cada ventana de 6 h: no usa las demás horas de la ventana, y la separación elegida con el entrenamiento cambia con h, el inicio de las ventanas y el episodio.
- Supuestos de Bayes sin base en los datos: el prior P[D] es lo que más cambia P[D | A] de una alarma (de 1.6 a 60.6 % entre 0.1 y 5 % con la falsa alarma del verano), y ni P[D] ni h se pueden estimar con los datos del Z24.
- Sin el modo 2, la detección baja a 76.3 % y 51.3 % y la decisión tarda de 5 a 7 días; con estos datos no se puede separar en el modo 2 el efecto de la preparación del efecto del daño, porque no hay mediciones con daño sin la preparación previa.
- La peor medición de cada ventana no se puede usar con la falsa alarma de una medición (lleva a inspeccionar con el puente sano): haría falta una falsa alarma por ventana.
