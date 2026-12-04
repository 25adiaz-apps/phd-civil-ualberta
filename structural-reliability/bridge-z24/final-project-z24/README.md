# Proyecto final CIV E 779: detección temprana de daño en el puente Z24

Proyecto final de *CIV E 779 – Machine Learning for Engineers* (University of Alberta). Modelos de machine learning entrenados solo con el puente sano predicen las frecuencias naturales $f_1$, $f_2$ y $f_3$ del puente Z24 a partir de la temperatura del pavimento. La diferencia entre lo medido y lo predicho (residuo) se combina con la distancia de Mahalanobis y se suaviza con un EWMA para activar alarmas de daño.

Esta carpeta contiene todo lo necesario para reproducir los resultados del informe y generar los entregables.

**La entrega es la versión en inglés** (archivos `_en`):

- `deliverables/z24_report.pdf`: el informe, copia de `paper/z24_early_damage_detection_en.pdf` (compilado con el anexo).
- `deliverables/z24_source_code.zip`: solo `notebook/z24_damage_detection_en.ipynb`, `data/ems_natural_frequencies.csv`, `data/ems_inventory.csv` y `requirements.txt`, con esas carpetas. El notebook se ejecuta desde la carpeta `notebook/` descomprimida (lee `../data/`); sin la carpeta `cache`, vuelve a calcular la validación cruzada de la red neuronal.

Las versiones en español (`paper/z24_early_damage_detection.tex` y `notebook/z24_damage_detection.ipynb`) quedan como respaldo; el notebook en español es además el que ejecuta `paper_results.ipynb` para escribir `results/` (mismo código y resultados).

## Estructura

```
final-project-z24/
  README.md, CLAUDE.md, requirements.txt
  data/            datos de entrada (dos CSV) y DATA_SOURCES.md
  notebook/
    z24_damage_detection.ipynb   notebook entregable: ÚNICA fuente de los resultados; solo estructura y código,
                                 las explicaciones están en el paper
    z24_damage_detection_en.ipynb  copia en inglés del entregable (mismo código y resultados); con ella se
                                 genera el anexo del paper
    narrative_backup.md          texto de las celdas markdown que tenía el notebook antes de simplificarlo
    paper_results.ipynb          ejecuta el entregable, agrega análisis que solo ilustran el paper (residuos
                                 por zona, error de ajuste, redes sin √I y comparación con la regresión
                                 lineal), guarda results/ y dibuja las figuras del paper
    cache/                       validación cruzada de la red neuronal (se recalcula si falta); la copia en
                                 inglés usa mlp_cross_validation_short_en.csv (mismos números)
  results/         tablas, resultados de cada medición y key_numbers.json (los genera paper_results.ipynb)
  paper/           informe en LaTeX (formato Optica), scripts de las figuras y PENDIENTES_EXPLICACIONES.md;
                   z24_early_damage_detection_en.tex es el informe entregado (en inglés) y
                   z24_early_damage_detection.tex, el original en español (respaldo)
  appendix/        mapping.csv y, generados: notebook.pdf (el notebook exportado), appendix_code.tex (anexo del
                   paper: las páginas de notebook.pdf), appendix_code_only.tex (versión anterior, solo código)
                   y consistency_report.md
  tools/           build_appendix.py, check_consistency.py, build_zip.py
  deliverables/    z24_report.pdf (copia de paper/z24_early_damage_detection_en.pdf) y z24_source_code.zip
                   (notebook en inglés, los dos CSV de data/ y requirements.txt)
                   (generados, no editar a mano)
```

## Instalación

Python 3.12. Desde la raíz del repositorio, con el entorno virtual activado (`.venv\Scripts\activate`):

```
pip install -r structural-reliability/bridge-z24/final-project-z24/requirements.txt
```

Para compilar el informe hace falta una distribución de LaTeX con `latexmk` y `pdftotext` (por ejemplo, MiKTeX). Para el anexo hacen falta Chrome o Edge y el script `../export_pdf.py` (en `structural-reliability/bridge-z24/`).

## Orden de ejecución

Todos los comandos se ejecutan desde la carpeta `final-project-z24/`.

1. Notebook entregable (unos 5 minutos):
   `jupyter nbconvert --to notebook --execute --inplace notebook/z24_damage_detection.ipynb`
   y su copia en inglés, que es la que va al anexo:
   `jupyter nbconvert --to notebook --execute --inplace notebook/z24_damage_detection_en.ipynb`
2. Resultados y figuras del paper (vuelve a ejecutar el entregable dentro):
   `jupyter nbconvert --to notebook --execute --inplace notebook/paper_results.ipynb`
3. Anexo: `python tools/build_appendix.py`. Exporta la copia en inglés del notebook a `appendix/notebook.pdf` con `../export_pdf.py`, usando los parámetros de ese script salvo el tamaño de página (Letter, como el paper) y un CSS que quita los espacios arriba de cada elemento. Después escribe `appendix/appendix_code.tex`, que inserta esas páginas en el paper con la etiqueta `app:An` de cada bloque.
4. Informe (versión en inglés, la entregada): `cd paper`, `latexmk -pdf z24_early_damage_detection_en.tex`, `cd ..`
5. Verificación: `python tools/check_consistency.py`. Compara `results/key_numbers.json` con `paper/z24_early_damage_detection_en.tex` (informe en `appendix/consistency_report.md`)
6. Entregables: `python tools/build_zip.py` (zip con `notebook/z24_damage_detection_en.ipynb`, `data/ems_natural_frequencies.csv`, `data/ems_inventory.csv` y `requirements.txt`) y copiar `paper/z24_early_damage_detection_en.pdf` a `deliverables/z24_report.pdf`

## Correspondencia entre el paper y el anexo

La clave común entre el paper y el notebook es el número de bloque A.n. En el notebook, cada bloque empieza con un encabezado `## A.n – título` que indica la sección del paper donde está la explicación. Si un bloque aparece en varios lugares, el encabezado se repite. Cada celda de código empieza con `# [A.n] Paper Section X.Y – descripción` y lleva la etiqueta `appendix` (cálculos) o `plot-only` (solo dibuja o muestra; lleva además `hide-input`, así que en el anexo se ve su salida pero no su código, que está completo en el zip). La versión solo con código (`appendix_code_only.tex`) incluye solo las celdas `appendix`. Las tablas y figuras del notebook tienen numeración propia del anexo, por bloque ("Tabla A.5.1", "Figura A.5.2"), sin indicar si están en el paper. El detalle por celda está en [appendix/mapping.csv](appendix/mapping.csv).

| Bloque | Sección del paper | Tablas y figuras del paper | Lugares en el notebook |
|---|---|---|---|
| A.1 Carga de datos | 2.A | Tabla 2, Fig. 3 | 1 |
| A.2 Limpieza de los datos | 2.B | Fig. 4 | 1 |
| A.3 Conjuntos de prueba y folds | 2.C | Tabla 3, Fig. 5 | 1 |
| A.4 Variables de entrada | 2.D.1 | Tabla 4 | 2 |
| A.5 Regresión lineal | 2.D.2 | Tablas 5–7, Figs. 6–8 | 3 |
| A.6 Red neuronal | 2.D.2 | Tablas 4 y 7, Figs. 8 y 9 | 1 |
| A.7 Regla de un error estándar | 2.D.3 | Tabla 8, Fig. 10 | 1 |
| A.8 Mahalanobis, EWMA y límite | 2.E y 3.D | Tabla 9, Figs. 11 y 12 | 3 |
| A.9 Evaluación con la prueba y ROC | 3.E | Tablas 9–10, Figs. 12–14 | 2 |

Sin código en el notebook (bloque "none" en `mapping.csv`): las Figs. 1 (esquema del método) y 2 (esquema del puente) son dibujos sin datos (`paper/make_figures.py`), y la Tabla 1 (acelerómetros) proviene de la documentación de los datos. La Tabla 11 (comparación con la regresión lineal) se calcula en `notebook/paper_results.ipynb`, sección 2.

Lo que el notebook explicaba y todavía no está en el paper está listado en [paper/PENDIENTES_EXPLICACIONES.md](paper/PENDIENTES_EXPLICACIONES.md); el texto original del notebook, en [notebook/narrative_backup.md](notebook/narrative_backup.md).

## Datos

Ver [data/DATA_SOURCES.md](data/DATA_SOURCES.md). Los datos crudos del monitoreo (EMS) no se incluyen.
