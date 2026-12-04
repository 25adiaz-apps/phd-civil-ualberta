# CLAUDE.md: proyecto final Z24 (CIV E 779)

Reglas para trabajar en esta carpeta. Se suman a las del `CLAUDE.md` de la raíz. Copia de las reglas de `../machine-learning-project/CLAUDE.md`, actualizada a esta carpeta.

## Proyecto

- Curso CIV E 779 (machine learning): detección temprana de daño en el puente Z24 a partir de las frecuencias naturales $f_1$, $f_2$, $f_3$ y la temperatura. Entrega: 04-12-2026 (informe en formato de artículo en `paper/`, código en un zip).
- **La entrega es la versión en inglés** (`_en`): `paper/z24_early_damage_detection_en.tex` y `notebook/z24_damage_detection_en.ipynb`. Las versiones en español quedan como respaldo. Se entregan `deliverables/z24_report.pdf`, copia de `paper/z24_early_damage_detection_en.pdf` (compilado con el anexo), y `deliverables/z24_source_code.zip`, generado con `tools/build_zip.py`, que tiene solo `notebook/z24_damage_detection_en.ipynb`, `data/ems_natural_frequencies.csv`, `data/ems_inventory.csv` y `requirements.txt` (con esas carpetas; el notebook se ejecuta desde `notebook/` y, sin `cache`, recalcula la validación cruzada).
- Esta carpeta es una copia limpia para generar los entregables. Los originales (`../machine-learning-project/`, `../paper/`) no se modifican desde aquí.
- **Principio no supervisado:** todo se desarrolla como si no hubiera información del daño. Modelos, hiperparámetros, λ y límites se eligen solo con el puente sano; los datos con daño se usan solo para evaluar, al final.
- Sin filtro de valores atípicos. Solo se excluyen la preparación del daño (05-08-1998 al 11-08-1998 13:15) y las mediciones incompletas.

## Archivos

- `notebook/z24_damage_detection.ipynb` es el entregable y la **única fuente de los resultados**. Solo tiene estructura y código: **toda la explicación está en el paper** y la clave común es el bloque A.n.
  - Markdown: solo la primera celda (título, objetivo y nota) y un encabezado por bloque, `## A.n – título` + "Explicación: paper, sección X.Y." (sin decir qué tablas o figuras produce). Si un bloque aparece en varios lugares, se repite su encabezado. No se agregan párrafos de interpretación ni ecuaciones.
  - Cada celda de código empieza con `# [A.n] Paper Section X.Y – descripción` (sin línea `# Produces:`) y lleva la etiqueta `appendix` o `plot-only`.
  - Las tablas y figuras del notebook tienen numeración propia del anexo, por bloque y en orden de aparición dentro del bloque: "Tabla A.5.1", "Figura A.5.2" (tablas y figuras se cuentan por separado). No se indica si están o no en el paper. `show_table(table, name, label, caption)`: `name` es el nombre de su archivo en `results/` (no se muestra); `label`, el número del anexo. Los comentarios, pies y títulos citan ecuaciones del paper ("Ec. 6"), bloques A.n y tablas y figuras del anexo ("Tabla A.7.1"), nunca tablas o figuras del paper.
  - Si se agrega, quita o mueve una celda, se actualizan su encabezado, `appendix/mapping.csv` y el anexo.
- `notebook/z24_damage_detection_en.ipynb`: copia en inglés del entregable, con el mismo código, las mismas celdas y los mismos resultados; solo cambian los textos (markdown, pies, columnas, ejes y leyendas: "Table A.5.1", "Figure A.5.2", "Eq. 6"). Usa `cache/mlp_cross_validation_short_en.csv`, la misma caché con las etiquetas en inglés. Con ella se genera el anexo del paper. Todo cambio del notebook en español se repite en la copia en inglés, que se ejecuta también.
- `notebook/narrative_backup.md`: respaldo del texto que tenía el notebook. `paper/PENDIENTES_EXPLICACIONES.md`: lo que falta explicar en el paper (lo redacta el usuario).
- `notebook/paper_results.ipynb` ejecuta el entregable con `%run`, guarda `results/` (incluido `key_numbers.json`) y dibuja las figuras del paper. No calcula los modelos del método; solo agrega, en su sección 2, análisis que sirven para ilustrar el paper (residuos por zona y por intervalo, error de ajuste, redes elegidas sin √I y comparación con la regresión lineal de la sección 3.F), que no van en el notebook de cálculos.
- `paper/make_results_figures.py` solo lee `results/` y dibuja; no recalcula nada.
- Anexo del paper: la copia en inglés del notebook entregable exportada a PDF con `../export_pdf.py` (sus parámetros, salvo tamaño Letter y el CSS de espacios que pone `tools/build_appendix.py`; el script no se modifica), insertado con `pdfpages` desde `appendix/appendix_code.tex`. `appendix/appendix_code_only.tex` es la versión anterior, solo código (se usa cambiando el `\input` del paper).
- `appendix/notebook.pdf`, `appendix/appendix_code*.tex` y `appendix/consistency_report.md` se generan con `tools/`; `deliverables/` también. No se editan a mano.
- Orden de ejecución: ver `README.md`.

## Formato

- Texto en español; código, variables y comentarios en inglés.
- Código simple para principiantes de Python: comentarios numerados por paso, bucles explícitos, if/elif, nada de trucos (sin comprensiones de listas, sin reasignar funciones, sin groupby); celdas cortas. Vale también para `tools/` y los scripts del paper.
- Semilla 42. Se dice "fold", no "pliegue".

## Forma de trabajo

- Respuestas en el chat en español, cortas. Hacer exactamente lo que se pide.
- En el paper (`paper/`) no redactar texto por cuenta propia: solo dar forma al texto dictado y agregar exactamente los elementos pedidos. La versión entregada es `paper/z24_early_damage_detection_en.tex` (traducción al inglés pedida por el usuario, con los mismos números, referencias, tablas y figuras); el original en español (`z24_early_damage_detection.tex`) queda como respaldo. `tools/check_consistency.py` revisa la versión en inglés.
- No modificar, mover ni borrar archivos fuera de esta carpeta. Antes de cada commit, `git status` y confirmar que los cambios propios están solo en esta carpeta; commit y push solo de esta carpeta.
- Después de cambiar el notebook: ejecutarlo (`jupyter nbconvert --to notebook --execute --inplace ...`), revisar el código de salida y volver a generar `results/`, figuras, anexo, PDF y verificación.
