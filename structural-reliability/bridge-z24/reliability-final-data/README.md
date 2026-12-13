# Datos de entrada del proyecto de confiabilidad (Z24)

Archivos de entrada de `z24_reliability_final.ipynb`. Los genera `z24_reliability_input_data.ipynb` (en `structural-reliability/bridge-z24/`) a partir de `cache/ems_fdd.npz` y de los archivos originales del proyecto de Machine Learning (`final-project-z24/`), que no se modifican.

| Archivo | Qué es | Qué cambia respecto del original |
|---|---|---|
| `ems_natural_frequencies.csv` | Frecuencias de los modos 1 a 3 y su MAC en cada medición horaria del EMS | En el bloque con daño (desde el 11.08.1998 13:15), los modos que el filtro MAC ≥ 0.7 eliminaba se recuperan con el pico más alto de la banda de búsqueda, sin exigir el MAC. Columnas nuevas: `recovered_f1` a `recovered_f3` (frecuencia recuperada sin el filtro) y `far_f1` a `far_f3` (recuperada a más de 3 desviaciones estándar de la mediana de su etapa de daño). Bloques sanos y preparación: sin cambios. |
| `all_blocks_detection.csv` | Una fila por medición usada: bloque, temperatura del pavimento, residuo de la red de cada modo, D2, Z y alarma | Bloques sanos: filas idénticas al original. Bloque con daño: 673 mediciones en vez de 494 (179 recuperadas), con el residuo de la misma red (reproducida) y D2, Z y alarma recalculados. Columnas nuevas: `stage` (etapa de daño) y `recovered` (la medición antes estaba excluida). |
| `ems_inventory.csv` | Inventario de las 5653 mediciones del EMS, con las temperaturas de cada sensor | Copia sin cambios. |
