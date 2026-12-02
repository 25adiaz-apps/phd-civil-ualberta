# Proyecto final CIV E 779: detección temprana de daño en el puente Z24

Proyecto final de *CIV E 779 – Machine Learning for Engineers* (University of Alberta). Modelos de machine learning entrenados solo con el puente sano predicen las frecuencias naturales $f_1$, $f_2$ y $f_3$ del puente Z24 a partir de la temperatura del pavimento. La diferencia entre lo medido y lo predicho (residuo) se combina con la distancia de Mahalanobis y se suaviza con un EWMA para activar alarmas de daño.

Esta carpeta contiene todo lo necesario para reproducir los resultados del informe y generar los entregables.

## Estructura

```
final-project-z24/
  README.md, CLAUDE.md, requirements.txt
  data/            datos de entrada (dos CSV) y DATA_SOURCES.md
  notebook/
    z24_damage_detection.ipynb   notebook entregable: ÚNICA fuente de los resultados
    paper_results.ipynb          ejecuta el entregable, guarda results/ y dibuja las figuras del paper
    cache/                       validación cruzada de la red neuronal (se recalcula si falta)
  results/         tablas, resultados de cada medición y key_numbers.json (los genera paper_results.ipynb)
  paper/           informe en LaTeX (formato Optica) y scripts de las figuras
  appendix/        mapping.csv, appendix_code.tex (generado) y consistency_report.md (generado)
  tools/           build_appendix.py, check_consistency.py, build_zip.py
  deliverables/    z24_report.pdf y z24_source_code.zip (generados, no editar a mano)
```

## Instalación

Python 3.12. Desde la raíz del repositorio, con el entorno virtual activado (`.venv\Scripts\activate`):

```
pip install -r structural-reliability/bridge-z24/final-project-z24/requirements.txt
```

Para compilar el informe hace falta una distribución de LaTeX con `latexmk` (por ejemplo, MiKTeX).

## Orden de ejecución

Todos los comandos se ejecutan desde la carpeta `final-project-z24/`.

1. Notebook entregable (unos 5 minutos):
   `jupyter nbconvert --to notebook --execute --inplace notebook/z24_damage_detection.ipynb`
2. Resultados y figuras del paper (vuelve a ejecutar el entregable dentro):
   `jupyter nbconvert --to notebook --execute --inplace notebook/paper_results.ipynb`
3. Código del anexo: `python tools/build_appendix.py`
4. Informe: `cd paper`, `latexmk -pdf z24_early_damage_detection.tex`, `cd ..`
5. Verificación: `python tools/check_consistency.py` (informe en `appendix/consistency_report.md`)
6. Entregables: `python tools/build_zip.py` y copiar `paper/z24_early_damage_detection.pdf` a `deliverables/z24_report.pdf`

## Correspondencia entre el paper y el anexo

Cada celda de código del notebook entregable empieza con `# [A.n] Paper Section X.Y – descripción` y `# Produces: ...` (tablas y figuras con la numeración del paper), y lleva la etiqueta `appendix` (cálculos, van al anexo) o `plot-only` (solo dibuja o muestra; va solo en el zip). El detalle por celda está en [appendix/mapping.csv](appendix/mapping.csv).

| Bloque | Sección del paper | Tablas y figuras del paper | Secciones del notebook |
|---|---|---|---|
| A.1 Carga de datos | 2.A | Fig. 3 | 1, 2 |
| A.2 Limpieza | 2.B | Fig. 4 | 3 |
| A.3 Conjuntos de prueba y folds | 2.C | Tabla 3, Fig. 5 | 4 |
| A.4 Variables de entrada | 2.D.1 | Tabla 4 | 5.2, 5.3 |
| A.5 Regresión lineal | 2.D.2 | Tablas 5–7, Figs. 6–8 | 5.1–5.3 |
| A.6 Red neuronal | 2.D.2 | Tablas 4 y 7, Fig. 8 | 5.4 |
| A.7 Regla de un error estándar | 2.D.3 | Tabla 8, Fig. 9 | 6.1 |
| A.8 Mahalanobis, EWMA y límite | 2.E | Tabla 9, Figs. 10–11 | 6.2, 7 |
| A.9 Evaluación con la prueba y ROC | 3.D | Tablas 9–10, Figs. 10, 12, 13 | 6.2, 8 |
| A.10 Comparación con la regresión lineal | 3.E | Tabla 11 | 9.1 |

Las Figs. 1 (esquema del método) y 2 (esquema del puente) son dibujos sin datos (`paper/make_figures.py`); la Tabla 1 (temperaturas por estación) se calcula en `notebook/paper_results.ipynb`; la Tabla 2 (acelerómetros) proviene de la documentación de los datos crudos.

## Datos

Ver [data/DATA_SOURCES.md](data/DATA_SOURCES.md). Los datos crudos del monitoreo (EMS) no se incluyen.
