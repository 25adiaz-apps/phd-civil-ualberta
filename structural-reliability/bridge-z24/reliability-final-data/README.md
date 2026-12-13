# Datos de entrada del proyecto de confiabilidad (Z24)

Archivos de entrada de `z24_reliability_final.ipynb`. Los genera `z24_reliability_input_data.ipynb` (en `structural-reliability/bridge-z24/`) a partir de `cache/ems_fdd.npz` y de los archivos originales del proyecto de Machine Learning (`final-project-z24/`), que no se modifican.

| Archivo | Qué es | Qué cambia respecto del original |
|---|---|---|
| `ems_natural_frequencies.csv` | Frecuencias de los modos 1 a 3 y su MAC en cada medición horaria del EMS | En el bloque con daño (desde el 11.08.1998 13:15), los modos que el filtro MAC ≥ 0.7 eliminaba se recuperan con el pico más alto de la banda de búsqueda, sin exigir el MAC. Una frecuencia recuperada que queda más de 3 desviaciones estándar por encima de la mediana de su etapa de daño se excluye como pico de otro modo (32 frecuencias: 31 del modo 3 y 1 del modo 1); en esas, la frecuencia y el MAC quedan vacíos. Columnas nuevas: `recovered_f1` a `recovered_f3` (frecuencia recuperada sin el filtro) y `other_mode_f1` a `other_mode_f3` (frecuencia excluida como pico de otro modo). Bloques sanos y preparación: sin cambios. |
| `all_blocks_detection.csv` | Una fila por medición usada: bloque, temperatura del pavimento, residuo de la red de cada modo, D2, Z y alarma | Bloques sanos: filas idénticas al original. Bloque con daño: 641 mediciones en vez de 494 (147 recuperadas), con el residuo de la misma red (reproducida) y D2, Z y alarma recalculados. Columnas nuevas: `stage` (etapa de daño), `recovered` (la medición antes estaba excluida) y `doubtful` (medición con daño con algún modo recuperado con MAC < 0.5; 48 mediciones). |
| `ems_inventory.csv` | Inventario de las 5653 mediciones del EMS, con las temperaturas de cada sensor | Copia sin cambios. |
