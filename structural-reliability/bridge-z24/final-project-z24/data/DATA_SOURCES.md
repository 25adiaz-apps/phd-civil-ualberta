# Fuentes de los datos

Los dos archivos de esta carpeta son copias de resultados intermedios del repositorio. Se generaron a partir de los datos crudos del monitoreo ambiental del puente Z24 (EMS, *Environmental Monitoring System*), medidos por el grupo de Mecánica Estructural de la KU Leuven del 10-11-1997 al 10-09-1998.

| Archivo | Contenido | Generado por |
|---|---|---|
| `ems_natural_frequencies.csv` | Una fila por medición horaria: código de la medición (`code`), fecha (`start`), si es del periodo sano (`healthy`), frecuencias naturales de los modos 1, 2 y 3 (`f1`, `f2`, `f3`, en Hz) identificadas con FDD a partir de las aceleraciones y su MAC con la forma de referencia (`mac1`, `mac2`, `mac3`) | `structural-reliability/bridge-z24/z24_natural_frequencies_ems.ipynb` (copia de `structural-reliability/bridge-z24/results/ems_natural_frequencies.csv`) |
| `ems_inventory.csv` | Inventario de las 5653 mediciones horarias: archivo de origen, canales, estadísticas de las aceleraciones y lecturas ambientales de cada sensor (entre ellas la temperatura del pavimento, `TP1` y `TP2`, y de la losa superior, `TDT2`, `TDT3`, `TDS1` y `TDS2`) | `structural-reliability/bridge-z24/z24_data_structure.ipynb` (copia de `structural-reliability/bridge-z24/cache/ems_inventory.csv`) |

**Los datos crudos del EMS no se incluyen** (archivos `Z24ems*.zip` y `pdt_*.zip`, unos 10 GB, en `structural-reliability/bridge-z24/datos/`, fuera de git). Solo hacen falta para regenerar estos dos CSV, no para ejecutar el notebook entregable.
