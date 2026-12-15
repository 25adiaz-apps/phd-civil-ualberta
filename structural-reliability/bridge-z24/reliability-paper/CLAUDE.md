# CLAUDE.md — figuras del paper (reliability-paper/)

Reglas para todas las figuras de [`paper_figures.ipynb`](paper_figures.ipynb), incluidas las que se agreguen después.

## Textos
- Todos los textos de las figuras en inglés (ejes, leyendas, nombres de bloques, unidades y anotaciones), definidos en el diccionario `LABELS` de la celda inicial. Ningún texto puesto a mano fuera de `LABELS`.
- Los textos impresos debajo de cada celda, también en inglés.
- Punto como separador decimal.

## Formato
- Cada figura se guarda en `figures/` como PNG a 300 dpi y como PDF, con el mismo nombre (`figure_NN_description`).
- 16 cm de ancho (una columna de página completa); alto según el contenido.
- Fuente de 9 pt en ejes y leyendas.
- Sin título dentro de la figura (el pie va en el paper).
- Paneles marcados (a), (b), (c)… en la esquina superior izquierda de cada uno.
- Fechas en formato día-mes-año con guiones (por ejemplo, 11-08-1998).
- La leyenda no tapa datos ni la letra del panel; si no cabe dentro de un panel, va abajo de la figura.

## Celdas
- Una celda de código por figura, que empieza con el comentario `# Figure N – description`.
- Debajo, una celda que imprime los números que cita el texto del paper y los compara con `z24_reliability_final.ipynb` (tabla, figura o sección de donde salen), con una línea final que dice si coinciden.

## Tablas
- Cada tabla del paper se guarda en `tables/` como CSV con encabezados en inglés (`table_NN_description.csv`; si una tabla tiene dos partes, dos archivos con el mismo número).
- Los valores se leen de las salidas guardadas de `z24_reliability_final.ipynb` (su "Tabla N"), tal como los reporta, con los textos traducidos al inglés.
- Una celda de código por tabla, que empieza con `# Table N – description`, y debajo una celda que compara la tabla con lo que se recalcula aquí, con una línea final que dice si coinciden. Lo que no se recalcula (por ejemplo, el bootstrap o la integral de Nataf) se dice en esa celda.

## Datos
- Los datos salen de `../reliability-final-data/`, con las mismas definiciones de `z24_reliability_final.ipynb` (Θ_i = f_i / f̂_i, bloques, episodio del 08-12 al 11-12-1997). No se recalculan resultados que ya estén en el notebook final.
- Si un número difiere del notebook final, se explica por qué (por ejemplo, datos con o sin el episodio) y se compara con el mismo cálculo.

## Código
- Código simple para principiantes: sin clases, lambdas, comprensiones de listas ni pandas encadenado; ciclos e `if` sencillos.
- Variables y comentarios en inglés; texto explicativo de las celdas markdown en español.
- Semilla fija (42) para cualquier dato aleatorio.
- Al terminar cada cambio: ejecutar el notebook completo, commit descriptivo y push (solo esta carpeta).
