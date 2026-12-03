# CLAUDE.md: proyecto final Z24 (CIV E 779)

Reglas para trabajar en esta carpeta. Se suman a las del `CLAUDE.md` de la raíz. Copia de las reglas de `../machine-learning-project/CLAUDE.md`, actualizada a esta carpeta.

## Proyecto

- Curso CIV E 779 (machine learning): detección temprana de daño en el puente Z24 a partir de las frecuencias naturales $f_1$, $f_2$, $f_3$ y la temperatura. Entrega: 04-12-2026 (informe en formato de artículo en `paper/`, código en un zip).
- Esta carpeta es una copia limpia para generar los entregables. Los originales (`../machine-learning-project/`, `../paper/`) no se modifican desde aquí.
- **Principio no supervisado:** todo se desarrolla como si no hubiera información del daño. Modelos, hiperparámetros, λ y límites se eligen solo con el puente sano; los datos con daño se usan solo para evaluar, al final.
- Sin filtro de valores atípicos. Solo se excluyen la preparación del daño (05-08-1998 al 11-08-1998 13:15) y las mediciones incompletas.

## Archivos

- `notebook/z24_damage_detection.ipynb` es el entregable y la **única fuente de los resultados**. Solo tiene estructura y código: **toda la explicación está en el paper** y la clave común es el bloque A.n.
  - Markdown: solo la primera celda (título, objetivo y nota) y un encabezado por bloque, `## A.n – título` + "Explicación: paper, sección X.Y. Produce: ... (numeración del paper)". Si un bloque aparece en varios lugares, se repite su encabezado. No se agregan párrafos de interpretación ni ecuaciones.
  - Cada celda de código empieza con `# [A.n] Paper Section X.Y – descripción` y `# Produces: ...` (numeración del paper) y lleva la etiqueta `appendix` o `plot-only`.
  - `show_table` y `show_figure` usan la numeración del paper ("Table 7 (paper)", "Fig. 3 (paper)") o "(not in the paper)"; los comentarios y títulos citan ecuaciones, tablas y figuras del paper y bloques A.n.
  - Si se agrega, quita o mueve una celda, se actualizan su encabezado, `appendix/mapping.csv` y el anexo.
- `notebook/narrative_backup.md`: respaldo del texto que tenía el notebook. `paper/PENDIENTES_EXPLICACIONES.md`: lo que falta explicar en el paper (lo redacta el usuario).
- `notebook/paper_results.ipynb` ejecuta el entregable con `%run`, guarda `results/` (incluido `key_numbers.json`) y dibuja las figuras del paper. No calcula los modelos del método; solo agrega, en su sección 2, análisis que sirven para ilustrar el paper (residuos por zona y por intervalo, error de ajuste, redes elegidas sin √I y comparación con la regresión lineal de la sección 3.F), que no van en el notebook de cálculos.
- `paper/make_results_figures.py` solo lee `results/` y dibuja; no recalcula nada.
- Anexo del paper: el notebook entregable exportado a PDF con `../export_pdf.py` (sus parámetros, salvo tamaño Letter y el CSS de espacios que pone `tools/build_appendix.py`; el script no se modifica), insertado con `pdfpages` desde `appendix/appendix_code.tex`. `appendix/appendix_code_only.tex` es la versión anterior, solo código (se usa cambiando el `\input` del paper).
- `appendix/notebook.pdf`, `appendix/appendix_code*.tex` y `appendix/consistency_report.md` se generan con `tools/`; `deliverables/` también. No se editan a mano.
- Orden de ejecución: ver `README.md`.

## Formato

- Texto en español; código, variables y comentarios en inglés.
- Código simple para principiantes de Python: comentarios numerados por paso, bucles explícitos, if/elif, nada de trucos (sin comprensiones de listas, sin reasignar funciones, sin groupby); celdas cortas. Vale también para `tools/` y los scripts del paper.
- Semilla 42. Se dice "fold", no "pliegue".

## Forma de trabajo

- Respuestas en el chat en español, cortas. Hacer exactamente lo que se pide.
- En el paper (`paper/`) no redactar texto por cuenta propia: solo dar forma al texto dictado y agregar exactamente los elementos pedidos. No traducir el paper.
- No modificar, mover ni borrar archivos fuera de esta carpeta. Antes de cada commit, `git status` y confirmar que los cambios propios están solo en esta carpeta; commit y push solo de esta carpeta.
- Después de cambiar el notebook: ejecutarlo (`jupyter nbconvert --to notebook --execute --inplace ...`), revisar el código de salida y volver a generar `results/`, figuras, anexo, PDF y verificación.
