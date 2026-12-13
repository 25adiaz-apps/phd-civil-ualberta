# Pendientes del notebook final (z24_reliability_final.ipynb)

## Reglas para los prompts siguientes
- Notebook entregable: código simple para principiantes (sin clases, lambdas, comprensiones de listas ni pandas encadenado); texto sencillo y directo: procedimiento, concepto de clase y razón de cada decisión; sin explicar notación ni detalles de archivos o código.
- Orden lógico: cada decisión se demuestra con la evidencia mostrada antes; sin usar resultados de otros notebooks ni de secciones posteriores. Las reglas de decisión se escriben antes de los resultados.
- Celdas de cálculo visibles; celdas que solo muestran tablas o figuras con la etiqueta "hide-input" y metadata jupyter.source_hidden = true.
- Mantener los comentarios y consultas del usuario ("comentario:" / "consulta:") hasta que se atiendan.
- Datos de entrada: carpeta reliability-final-data/.
- Alcance: desde el final de la sección 6, solo mediciones con T_pav ≥ 0 °C.

## Correcciones pendientes en secciones ya hechas
- Ninguna por ahora.

## Secciones por hacer
- Sección 11. Bayes: P[D | A] con P[A | D] del bloque con daño y la falsa alarma observada (no la supuesta), justificado como incertidumbre del modelo de distribución (07_Statistical inference, diapositiva 11; sesión 13) y la opción 2 de la sesión 10 (tratar el error como variable aleatoria y ver su efecto). Actualización recursiva con promedios diarios (autocorrelación) y una probabilidad diaria de aparición de daño h, para que P[D] no quede "ciega" tras muchos días sanos.
- Sección 12. Sensibilidad: prior P[D]; h; falsa alarma supuesta contra observada; con y sin el episodio del 8 al 11.12.1997; con y sin las mediciones dudosas.
- Sección 13. Limitaciones e investigación futura (lista de abajo).

## Por revisar
- Decisiones tomadas sin que se pidieran:
  - Sección 6, Tabla 17: columna "Diferencia con el menor" del BIC total, para leer directamente la diferencia de 133.
  - Sección 6, Tabla 18: además de la autocorrelación con 1 h, la de la submuestra de una medición por día, como evidencia de que submuestrear reduce la autocorrelación.
  - Sección 7.1: Ec. 13 con la fórmula del coeficiente de correlación, como concepto de clase.
  - Sección 8, Figura 17: cada par se dibuja en su propio espacio normal independiente (Cholesky del par), porque con las U de los tres modos la región Z_3 ≤ c depende de U_3, que no aparece en un gráfico de dos variables.
  - Sección 9: se usan los umbrales de Nataf de la Tabla 29 (no los de independencia), porque son la regla de alarma de la sección 8.
  - Sección 9.2: la conclusión compara la suma de las alarmas por modo con la unión (6.60 % y 5.99 % en el entrenamiento al 5 %) y las alarmas de pares con Nataf (0.61 % y 0.23 %), para separar el efecto de las marginales y de la dependencia.
  - Sección 10: los nombres y descripciones de las cinco etapas de daño se escriben en el texto, para que el lector sepa qué daño hay en cada una.
  - Sección 10.2: el tiempo hasta la alarma se mide hasta la hora en que se completa la racha (no hasta su inicio), y dos mediciones son seguidas si están a menos de 1.5 h (igual que en la sección 5).
  - Sección 10.2 y 10.3: se usan todas las mediciones con daño (también las dudosas); el efecto de las dudosas se muestra solo en 10.1, como se pidió.
  - Sección 10.3: la Tabla 36 agrega la fila "Todo el bloque" además de las etapas.
  - Sección 10.4: la conclusión advierte que la caída de f_2 en la preparación (4.8 %, Tabla 1) supera la caída que hace sonar la alarma del modo 2, porque es evidencia ya mostrada que afecta la lectura de la detección.
- Falsa alarma para Bayes (sección 11): hay que escribir la regla antes de aplicarla. Opción A: la del verano de prueba (6.17 % al 5 %; 3.40 % al 1 %), porque tiene condiciones de temperatura parecidas a las del daño (agosto y septiembre, 14 a 41.5 °C). Opción B: los dos bloques de prueba juntos (4.63 % al 5 %; 2.31 % al 1 %), porque usa todos los datos que no entraron a ningún ajuste, aunque el invierno es frío y de deshielo. La opción no elegida va a la sensibilidad (sección 12), junto con la del entrenamiento y la supuesta. Decisión pendiente del usuario.
- Títulos de 9.1 y 9.2: posible cambio a "9.1 Falsa alarma del sistema (cualquier modo)" y "9.2 Falsa alarma de cada modo y de cada par de modos", porque "unión" puede confundir. Pendiente de confirmar.
- Dato de la sección 8 para la discusión: la correlación entre modos casi no cambia los umbrales (0.0003 o menos frente a suponer independencia), porque las correlaciones ρ_Z son pequeñas (0.14 a 0.21).
- Resultados de la sección 9 que afectan las secciones 10 a 13:
  - La falsa alarma real depende del bloque y del nivel: λ = 1.20 y 1.47 en el entrenamiento, 0.50 y 0.84 en el invierno de prueba, y 1.23 y 3.40 en el verano de prueba (5 % y 1 %).
  - Sección 10: en el verano de prueba, el modo 1 suena en el 2.47 % de las horas al 1 % (supuesta 0.34 %). El bloque con daño también es de calor, así que parte de sus alarmas del modo 1 podrían no deberse al daño; conviene ver la detección por modo.
  - Al 1 %, la falsa alarma real se aleja más de la supuesta (λ hasta 3.40): el nivel de 1 % es menos confiable que el de 5 %.
- Resultados de la sección 10 que afectan las secciones 11 a 13:
  - P[A | D] es 100 % al 5 % y 99.1 % al 1 % (de 96.6 a 100 % por etapa): en Bayes, P[A | D] queda cerca de 1, así que P[D | A] dependerá sobre todo de la falsa alarma y del prior.
  - El modo 2 aporta casi toda la detección (99.7 % de las horas al 5 %), pero f_2 ya había bajado 4.8 % en la preparación del daño (Tabla 1), más que la caída que hace sonar su alarma (3.11 % al 5 % y 4.37 % al 1 %). Conviene una sensibilidad con la detección sin el modo 2 (solo modos 1 y 3).
  - Las mediciones dudosas casi no cambian la detección (99.0 % sin ellas al 1 %): la sensibilidad con y sin ellas (sección 12) mostrará poco efecto en P[A | D].
  - El modo 1 suena en el verano sano más de lo supuesto (4.0 % al 5 % y 2.5 % al 1 %), aunque con daño queda muy por encima (33 a 93 % por etapa al 5 %).

## Limitaciones para la sección 13
- Temperaturas bajo 0 °C fuera del análisis: la red predice con menos precisión y no hay datos con daño en esa zona; tema de investigación futura.
- Criterio de identificación distinto: MAC ≥ 0.7 en los bloques sanos y sin filtro de MAC en el bloque con daño; 70 de 134 frecuencias recuperadas del modo 3 tienen MAC < 0.5 (48 mediciones dudosas).
- Episodio del 8 al 11.12.1997 excluido del ajuste: causa desconocida; la alarma no queda calibrada para eventos así.
- Verano de prueba: sesgo de la red en el modo 2 (media de Θ_2 = 0.987).
- Horas aisladas: se mantienen; su efecto se trata con los promedios diarios en Bayes.
- Nataf subestima la frecuencia de modos bajos a la vez (cola baja conjunta).
- Autocorrelación horaria: afecta las pruebas de bondad de ajuste, el BIC (favorece candidatas con más parámetros) y los intervalos.
- La cola más extrema (θ de 0.91 a 0.95) queda por debajo de todas las candidatas: incertidumbre en umbrales muy exigentes.
- Incertidumbre del modelo de distribución: la falsa alarma supuesta puede diferir de la real.
- Falsa alarma real mayor que la supuesta en el entrenamiento (λ = 1.20 al 5 % y 1.47 al 1 %) y en el verano de prueba al 1 % (λ = 3.40): las marginales no describen bien la cola baja (modo 3 en el entrenamiento, modo 1 en el verano de prueba).
- Bloques de prueba cortos (238 y 324 horas con T_pav ≥ 0 °C): intervalos de Clopper–Pearson anchos, y además más angostos de lo que deberían por la autocorrelación.
- Detección del modo 2 mezclada con el cambio de la preparación del daño: f_2 bajó 4.8 % antes del primer descenso de la pila, más que la caída que hace sonar su alarma; la detección inmediata no se puede atribuir solo al daño.
- Efecto del calor en el modo 1: en el verano sano suena más de lo supuesto (4.0 % y 2.5 %); parte de sus alarmas con daño podría deberse a la temperatura, aunque con daño suena mucho más (33 a 93 % por etapa al 5 %).
- El daño de los ensayos del Z24 es grande frente a los umbrales (detección cercana al 100 %): el análisis no mide la capacidad de detectar daños pequeños; la etapa más difícil es la primera (96.6 % al 1 %).
