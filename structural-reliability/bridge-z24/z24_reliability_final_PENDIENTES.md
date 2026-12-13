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
- Sección 10. Verificación con el daño: detección por etapa y tiempo a la primera alarma (también con 2 y 3 alarmas seguidas), con y sin las 48 mediciones dudosas (columna doubtful).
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
- Dato de la sección 8 para la discusión: la correlación entre modos casi no cambia los umbrales (0.0003 o menos frente a suponer independencia), porque las correlaciones ρ_Z son pequeñas (0.14 a 0.21).
- Resultados de la sección 9 que afectan las secciones 10 a 13:
  - La falsa alarma real depende del bloque y del nivel: λ = 1.20 y 1.47 en el entrenamiento, 0.50 y 0.84 en el invierno de prueba, y 1.23 y 3.40 en el verano de prueba (5 % y 1 %).
  - Para Bayes (sección 11) conviene usar la falsa alarma real de los dos bloques de prueba juntos, que no entraron a ningún ajuste: 4.63 % (3.04 a 6.71 %) al 5 % y 2.31 % (1.24 a 3.92 %) al 1 % (26 y 13 de 562 horas). En la sensibilidad (sección 12): la del entrenamiento, la del verano solo (el bloque más parecido al daño, todo con calor) y la supuesta.
  - Sección 10: en el verano de prueba, el modo 1 suena en el 2.47 % de las horas al 1 % (supuesta 0.34 %). El bloque con daño también es de calor, así que parte de sus alarmas del modo 1 podrían no deberse al daño; conviene ver la detección por modo.
  - Al 1 %, la falsa alarma real se aleja más de la supuesta (λ hasta 3.40): el nivel de 1 % es menos confiable que el de 5 %.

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
