# Pendientes del paper

Lista de lo que falta revisar o agregar. Se revisa al final.

## Metodología

### 2.1 Datos

### 2.2 Limpieza de datos

- [ ] **No se quitaron valores atípicos:** el monitoreo real tendrá los mismos errores de identificación, así que el modelo y el límite deben verlos.

### 2.3 División de los datos y validación

- [ ] Los conjuntos de prueba no se usaron para ninguna decisión (variables, modelos, hiperparámetros, $\lambda$, percentil ni límite).

### 2.4 Modelo del comportamiento sano

- [ ] Confirmar en el PDF de Peeters y De Roeck (2001) las dos afirmaciones que se les atribuyen (asfalto congelado y modelo con temperaturas de horas anteriores).

## Resultados

- [ ] Redactados por Claude a partir de `z24_step_by_step_short_compact.ipynb` (secciones 5 a 9): revisar la redacción y ajustarla a tu tono.
- [ ] **Extensión:** el documento usa `shortarticle` (formato carta) y Resultados tiene 8 figuras y 7 tablas. Revisar el límite de páginas de la revista y decidir qué figuras o tablas quitar o pasar a material suplementario.
- [ ] Las figuras de Resultados se generan con `make_results_figures.py` (repite los cálculos de `z24_step_by_step_short_compact.ipynb`; tarda unos 2 minutos).

## Otros

- [ ] Título (todavía dice "TITTLE HERE").
- [ ] **Idioma:** el preámbulo pone el español como idioma principal (`\PassOptionsToPackage{main=spanish,...}{babel}`, primera línea del `.tex`). Por eso las tablas dicen "Tabla". Al traducir al inglés, borrar esa línea.
- [ ] Secciones finales (*back matter*): Funding, Acknowledgment, Disclosures y Data availability (obligatoria). Están comentadas al final del `.tex`; opciones en `GUIA_TEMPLATE.md`.
- [ ] **Accesibilidad de las figuras (regla de Optica):** no distinguir elementos solo por el color. Revisar sobre todo la Fig. 5 (folds por color) y la Fig. 1 (cajas en azul).
- [ ] Verificar las referencias Peeters2001, Brincker2001, Stefan1891, Breiman1984 y Hastie2009 en el `.bib`.
