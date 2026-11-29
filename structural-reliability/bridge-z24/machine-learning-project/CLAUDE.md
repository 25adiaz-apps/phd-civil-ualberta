# CLAUDE.md: proyecto de ML del puente Z24

Reglas para trabajar en esta carpeta (también en sesiones de Claude Code en la nube). Se suman a las del `CLAUDE.md` de la raíz.

## Proyecto

- Curso de machine learning: detección temprana de daño en el puente Z24 a partir de las frecuencias naturales $f_1$, $f_2$, $f_3$ y la temperatura. Entrega: 04.12.2026 (informe en formato de artículo, en `../paper/`).
- **Principio no supervisado:** todo se desarrolla como si no hubiera información del daño. Los modelos, hiperparámetros, λ y límites se eligen solo con el puente sano; los datos con daño se usan solo para evaluar, al final.
- Sin filtro de valores atípicos: el monitoreo real tendrá los mismos errores de identificación. Solo se excluyen la preparación del daño (05.08–11.08.1998 13:15) y las mediciones sin valor.
- Objetivo de las alarmas: detectar el daño lo antes posible. Cero falsas alarmas no es el objetivo; se aceptan unas pocas, siempre que no sean excesivas.
- Modelos acordados: media (referencia), regresión lineal, red neuronal (MLP) y random forest. No SVR (no se vio en clase) ni Ridge. Las variables se agregan de forma progresiva, cada una justificada con los residuos.

## Notebook principal: `z24_step_by_step.ipynb`

- Muestra el proceso en el orden lógico en que se descubrió: cada paso tiene un análisis, su interpretación ("Qué se ve") y la decisión. Nunca se menciona una decisión, variable o método antes del paso que llega a ella. Las hipótesis se presentan como hipótesis.
- **Se genera con `build_step_by_step.py`**: los cambios se hacen en ese script, no a mano en el notebook. Después:
  ```
  python build_step_by_step.py
  jupyter nbconvert --to notebook --execute --inplace z24_step_by_step.ipynb
  ```
  Revisar el código de salida de nbconvert (si falla, el notebook queda sin salidas). Las validaciones cruzadas largas se leen de `step_by_step_cache/`.
- Datos de entrada: `../results/ems_natural_frequencies.csv` y `../cache/ems_inventory.csv`.
- `z24_model_selection_v2.ipynb` y `z24_early_damage_detection.ipynb` son versiones anteriores: no se modifican.

## Formato

- Texto en español; código, variables y comentarios en inglés.
- Numeración académica: "**Tabla N.**" arriba de la tabla, "**Figura N.**" debajo de la figura (fuera del gráfico, con paneles (a), (b)...), ecuaciones con `\tag{N}`. Se usan `show_table(df, N, caption)` y `show_figure(fig, N, caption)` con números literales. Al insertar o quitar algo, se renumera todo (también las referencias "Ec. N", "Tabla N", "Figura N", "paso N" del texto y "Eq. N", "step N" del código).
- Código simple para principiantes: comentarios numerados por paso, bucles explícitos, if/elif, nada de trucos.
- Semilla 42. Se dice "fold", no "pliegue".

## Forma de trabajo

- Respuestas en el chat en español, cortas. Hacer exactamente lo que se pide, sin agregar tablas, secciones ni sugerencias.
- Avisar antes de cualquier cambio respecto a lo acordado (modelos, variables, métodos); no cambiar nada por cuenta propia.
- Cuando pregunte qué falta, reportar solo errores y contradicciones, no detalles de estilo del código.
- Después de cada cambio: regenerar y ejecutar el notebook, y hacer commit y push solo de los archivos cambiados de esta carpeta.
- En el paper (`../paper/`) no redactar texto por cuenta propia: solo dar forma al texto que yo dicte y agregar exactamente los elementos pedidos.
