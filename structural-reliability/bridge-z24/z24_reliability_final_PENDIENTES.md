# Pendientes del notebook final (z24_reliability_final.ipynb)

## Reglas para los prompts siguientes
- Notebook entregable: código simple para principiantes (sin clases, lambdas, comprensiones de listas ni pandas encadenado); texto sencillo y directo: procedimiento, concepto de clase y razón de cada decisión; sin explicar notación ni detalles de archivos o código.
- Orden lógico: cada decisión se demuestra con la evidencia mostrada antes; sin usar resultados de otros notebooks ni de secciones posteriores. Las reglas de decisión se escriben antes de los resultados.
- Celdas de cálculo visibles; celdas que solo muestran tablas o figuras con la etiqueta "hide-input" y metadata jupyter.source_hidden = true.
- Mantener los comentarios y consultas del usuario ("comentario:" / "consulta:") hasta que se atiendan.
- Datos de entrada: carpeta reliability-final-data/.
- Alcance: desde el final de la sección 6, solo mediciones con T_pav ≥ 0 °C.

## Correcciones pendientes en secciones ya hechas
- Sección 7.3, regla (b): definir un criterio objetivo para "coincide": comparar el número observado de pares bajos a la vez con el intervalo binomial del número predicho por la normal bivariada; si queda fuera, no coincide. Escribir la regla antes de los resultados.

## Secciones por hacer
- Sección 8. Función de estado límite y regla de alarma: g_i = Θ_i − q_i por modo; alarma si algún g_i ≤ 0 (sistema en serie); umbrales q_i a partir de la conjunta de Nataf (sección 7) para una falsa alarma total supuesta.
- Sección 9. Falsa alarma supuesta contra real: en el entrenamiento, en el invierno de prueba (solo sus 238 horas con T_pav ≥ 0 °C) y en el verano de prueba, con intervalos de Clopper–Pearson. Nota: en 7.3 los modos bajan juntos más de lo que predice Nataf; eso hace que Nataf sobreestime la probabilidad de la unión, así que la falsa alarma predicha quedaría del lado conservador. Comprobarlo con los datos.
- Sección 10. Verificación con el daño: detección por etapa y tiempo a la primera alarma (también con 2 y 3 alarmas seguidas), con y sin las 48 mediciones dudosas (columna doubtful).
- Sección 11. Bayes: P[D | A] con P[A | D] del bloque con daño y la falsa alarma observada (no la supuesta), justificado como incertidumbre del modelo de distribución (07_Statistical inference, diapositiva 11; sesión 13) y la opción 2 de la sesión 10 (tratar el error como variable aleatoria y ver su efecto). Actualización recursiva con promedios diarios (autocorrelación) y una probabilidad diaria de aparición de daño h, para que P[D] no quede "ciega" tras muchos días sanos.
- Sección 12. Sensibilidad: prior P[D]; h; falsa alarma supuesta contra observada; con y sin el episodio del 8 al 11.12.1997; con y sin las mediciones dudosas.
- Sección 13. Limitaciones e investigación futura (lista de abajo).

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
