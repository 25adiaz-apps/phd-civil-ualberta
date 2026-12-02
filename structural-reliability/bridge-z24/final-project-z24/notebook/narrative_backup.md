# Respaldo de la narrativa del notebook

Texto completo de todas las celdas markdown de `notebook/z24_damage_detection.ipynb` antes de simplificarlo (segunda pasada, 02-12-2026), en orden, con su número de celda y la sección del notebook a la que pertenecen. Los números de celda son los de esa versión (commit 048d2e2).

---

## Celda 0 — sección: (antes de la sección 1)

# Z24: detección temprana de daño con machine learning

**Objetivo:** detectar el daño del puente lo antes posible a partir de sus frecuencias naturales, sin confundir con daño los cambios que produce la temperatura.

**Principio:** los modelos y el algoritmo de detección se construyen solo con mediciones del puente sano, como ocurriría en un puente real. Las mediciones con daño se usan únicamente para la evaluación final.

**Índice**
1. [Importación de datos](#sec1)
2. [Análisis exploratorio](#sec2)
3. [Limpieza de los datos](#sec3)
4. [Conjuntos de entrenamiento, validación y prueba](#sec4)
5. [Entrenamiento y evaluación de modelos](#sec5)
6. [Modelo seleccionado para cada frecuencia](#sec6)
7. [Algoritmo de detección de daño](#sec7)
8. [Evaluación de la detección de daño](#sec8)
9. [Resultados y limitaciones](#sec9)

---

## Celda 2 — sección: 1. Importación de datos

---
<a id="sec1"></a>
## 1. Importación de datos

Los datos corresponden a las mediciones horarias del monitoreo continuo del puente Z24, del 10-11-1997 al 10-09-1998:

- Frecuencias naturales de los modos 1, 2 y 3 ($f_1$, $f_2$, $f_3$), obtenidas de las aceleraciones de cada medición con el método de descomposición en el dominio de la frecuencia (FDD).
- Temperatura del pavimento, $T_\text{pav}$, y de la losa, $T_\text{losa}$.

El puente está sano hasta el 04-08-1998; desde el 11-08-1998 se le aplican daños progresivos.

---

## Celda 4 — sección: 2. Análisis exploratorio

---
<a id="sec2"></a>
## 2. Análisis exploratorio

---

## Celda 6 — sección: 2. Análisis exploratorio

Las dos temperaturas tienen una correlación de 0.982, lo cual indica una posible redundancia. En la Figura 1 se puede observar que existe una aparente relación bilineal entre la temperatura del pavimento y las frecuencias naturales del puente. Peeters y De Roeck (2001) atribuyeron este efecto al congelamiento de la capa de asfalto, que rigidiza mucho más el tablero. Además, se puede observar que con temperaturas bajo 0 °C la dispersión de las mediciones es mayor que con temperaturas sobre 0 °C.

---

## Celda 7 — sección: 3.1 Preparación del daño

---
<a id="sec3"></a>
## 3. Limpieza de los datos

### 3.1 Preparación del daño

Del 05-08-1998 al 11-08-1998 se instaló el sistema para el primer descenso de la pila. Se comparan las mediciones de ese periodo con las del puente sano para ver si hubo alguna alteración en las frecuencias naturales del puente (Tabla 1, Figura 2).

---

## Celda 11 — sección: 3.2 Mediciones incompletas

La mediana de $f_2$ disminuye aproximadamente un 4.7 % a la misma temperatura, mientras que las de $f_1$ y $f_3$ se mantienen prácticamente sin cambio, pese a que aumenta su dispersión. Un aumento de la masa del puente bajaría todas las frecuencias; que una baje y las otras no indica que hubo una modificación en la distribución de las rigideces del puente.

Se decide excluir las mediciones de la preparación del daño de los conjuntos de entrenamiento, validación y prueba de los modelos de machine learning.

### 3.2 Mediciones incompletas

Se descartan las mediciones incompletas, es decir, las que no tienen alguna de las tres frecuencias o alguna de las dos temperaturas.

---

## Celda 13 — sección: 4.1 Conjuntos de prueba

---
<a id="sec4"></a>
## 4. Conjuntos de entrenamiento, validación y prueba

### 4.1 Conjuntos de prueba

Dado que las mediciones de una hora y la siguiente son muy parecidas, los conjuntos de entrenamiento y prueba se forman con bloques de mediciones continuas en vez de hacerlo de forma totalmente aleatoria. Así se evita que la prueba tenga mediciones casi iguales a las del entrenamiento, lo que podría dar un error demasiado optimista.

Se reservan tres bloques de prueba: puente sano en invierno (mediciones bajo 0 °C), puente sano en verano (dado que los daños se aplicaron en verano) y puente con daño.

Para el invierno se comparan tres pares de semanas con helada moderada (sin la helada más fría, para quedar dentro del rango del entrenamiento). Cada medición bajo 0 °C que va a la prueba se le quita al entrenamiento (Tabla 2).

---

## Celda 16 — sección: 4.1 Conjuntos de prueba

Se elige la helada del 15-12-1997 al 28-12-1997, con 82 mediciones bajo 0 °C, para aprovechar el máximo de mediciones bajo 0 °C posible en el entrenamiento y, al mismo tiempo, probar los modelos del puente sano con mediciones bajo 0 °C. Los bloques de entrenamiento y prueba se muestran en la Figura 3.

---

## Celda 19 — sección: 4.2 Folds de validación cruzada

### 4.2 Folds de validación cruzada

Los folds se arman con la misma lógica que los bloques de prueba (sección 4.1): por bloques de tiempo y no al azar, para evitar que el modelo memorice mediciones del entrenamiento muy parecidas a las de validación y el error resulte demasiado optimista.

Se cuentan los episodios de helada del conjunto de entrenamiento (mediciones continuas por debajo de 0 °C) y luego se compara cuántas mediciones bajo 0 °C recibe cada fold con bloques de una semana o de un mes, repartidos por turnos en $k = 5$ folds (Tabla 3).

---

## Celda 24 — sección: 4.3 Métrica

Se decide utilizar folds con bloques de una semana, ya que tienen una distribución más equilibrada de las mediciones bajo 0 °C. En la Figura 4 se muestran las mediciones de temperatura de cada fold.

### 4.3 Métrica

Para cuantificar el error de cada modelo se utiliza la raíz del error cuadrático medio (RMSE) de los residuos de cada modo $m$ y medición $i$:

$$
r_{m,i} = f_{m,i} - \hat{f}_{m,i}
\tag{1}
$$

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} r_{m,i}^2}
\tag{2}
$$

donde $f_{m,i}$ es la frecuencia medida, $\hat{f}_{m,i}$ la predicha por un modelo ajustado sin el fold de la medición $i$ y $n$ el número de mediciones.

El RMSE se calcula por modo, en total y por separado bajo y sobre 0 °C, para conocer la precisión de los modelos tanto sobre como bajo 0 °C.

---

## Celda 25 — sección: 5.1 Regresión lineal con dos pendientes

---
<a id="sec5"></a>
## 5. Entrenamiento y evaluación de modelos

Se empieza por el modelo más simple y se agrega complejidad de acuerdo con los resultados.

### 5.1 Regresión lineal con dos pendientes

Dado el quiebre alrededor de 0 °C de la Figura 1, el primer modelo es una regresión lineal con la temperatura $T$ y $\min(T, 0)$ como variables de entrada:

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0)
\tag{3}
$$

donde $\hat{f}_m$ es la frecuencia predicha del modo $m$, $\beta_0$ la frecuencia a 0 °C, $\beta_1$ la pendiente sobre 0 °C y $\beta_2$ su cambio bajo 0 °C (la pendiente bajo 0 °C es $\beta_1 + \beta_2$). $T$ es la temperatura de entrada: el modelo se ajusta con $T_\text{pav}$ y con $T_\text{losa}$ (Tablas 4 y 5, Figuras 5 y 6).

---

## Celda 32 — sección: 5.1 Regresión lineal con dos pendientes

En la Figura 6 se puede observar que los residuos no se reparten al azar alrededor de cero. Esto indica que no se están considerando todas las variables que influyen en las frecuencias naturales del puente. Además, cerca de 0 °C, con la misma temperatura, unas veces el puente está mucho más rígido que otras.

---

## Celda 33 — sección: 5.2 Regresión lineal con la historia de la temperatura

### 5.2 Regresión lineal con la historia de la temperatura

No toda la estructura tiene la misma temperatura en todos sus puntos: el calor entra y sale por la superficie y avanza de forma progresiva hacia el interior, por lo que el tablero se enfría y se calienta con retraso respecto al pavimento. Como solo se mide la temperatura en la superficie del pavimento y en la losa, se agregan variables que representan ese enfriamiento y calentamiento progresivo. Peeters y De Roeck (2001) encontraron que un modelo que incluye las temperaturas de las horas anteriores predice mejor las frecuencias naturales del Z24 que un modelo que solo usa la temperatura actual.

Se usa la temperatura media de las últimas $w$ horas, con $w$ = 6, 12, 24, 48, 72 y 168 h:

$$
\bar{T}_{w,i} = \frac{1}{n_{w,i}} \sum_{j\,:\; t_i - w < t_j \le t_i} T_j
\tag{4}
$$

donde $T_j$ es la temperatura de la medición $j$, $t_j$ su hora y $n_{w,i}$ el número de mediciones con temperatura en las últimas $w$ horas.

A la historia se le da la misma forma que a la temperatura del momento, con un quiebre en 0 °C:

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0) + \beta_3 \, \bar{T}_w + \beta_4 \, \min(\bar{T}_w, 0)
\tag{5}
$$

donde $\bar{T}_w$ es la media de las últimas $w$ horas y los $\beta$ son los parámetros de la regresión lineal.

Se prueba cada ventana por separado y todas juntas, tanto con la temperatura del pavimento como con la de la losa (Figura 7, Tabla 6), y se analizan los residuos de la mejor opción de cada modo (Figura 8).

---

## Celda 42 — sección: 5.3 Índice de congelamiento

Los residuos del modelo mejoran al añadir la historia de la temperatura. En las tres frecuencias, la temperatura del pavimento fue la que dio los residuos más bajos (Tabla 6). Considerando además que la correlación entre la temperatura del pavimento y la de la losa es aproximadamente 1, de aquí en adelante solo se utiliza la temperatura del pavimento.

En la Figura 8 se puede observar que los residuos siguen teniendo forma (no se reparten al azar alrededor de cero), lo cual sugiere que hay variables que no se están considerando.

### 5.3 Índice de congelamiento

Se propone utilizar el índice de congelamiento (°C·h), con base en la ecuación propuesta por Stefan (1891) para estimar el crecimiento del espesor del hielo, que se aplica en ingeniería de pavimentos y suelos para estimar hasta qué profundidad se congelan. Se aplica en este análisis porque la rigidez del puente bajo 0 °C depende de cuánto se ha congelado la estructura en profundidad. Por lo tanto, se agrega $\sqrt{I}$ a los mejores modelos de regresión lineal obtenidos en la sección 5.2 (Tabla 7, Figura 9).

$$
I_i = \max\left(0,\; I_{i-1} - T_{\text{pav},i} \, \Delta t_i\right)
\tag{6}
$$

donde $I_i$ es el índice en la medición $i$, $T_{\text{pav},i}$ la temperatura del pavimento y $\Delta t_i$ las horas desde la medición anterior.

---

## Celda 47 — sección: 5.3 Índice de congelamiento

El índice de congelamiento no mejora el RMSE de la regresión lineal (Tabla 7). El modelo necesita aplanarse con el frío intenso y curvarse con el calor (Figura 9), por lo que se decide probar modelos que puedan aprender esta forma por sí solos.

---

## Celda 48 — sección: 5.4 Red neuronal

### 5.4 Red neuronal

Se prueba una red neuronal multicapa (perceptrón multicapa) con las siguientes características:

- **Entradas:** $T_\text{pav}$, sus medias de 6, 12, 24, 48, 72 y 168 h y $\sqrt{I}$ (Ec. 6).
- **Hiperparámetros:** capas ocultas (una de 10 o 30 neuronas; dos de 30, 50 o 100; tres de 30 o 50) y `alpha` (0.0001, 0.01, 0.1 o 1).
- Parada temprana con el 10 % de los folds de ajuste y semilla 42.

Se evalúa con la misma validación cruzada (Figuras 10 y 11).

---

## Celda 53 — sección: 5.4 Red neuronal

En general, las redes neuronales mejoran la predicción de las frecuencias naturales de los tres modos: reducen el error y también la dispersión de los residuos (Figuras 10 y 11).

---

## Celda 54 — sección: 6.1 Selección con la regla de un error estándar

---
<a id="sec6"></a>
## 6. Modelo seleccionado para cada frecuencia

### 6.1 Selección con la regla de un error estándar

El RMSE de validación es el promedio de solo 5 folds y varía de un fold a otro, por lo que el candidato con el menor RMSE puede resultar el mejor en parte por azar. Además, al comparar 36 candidatos, el menor RMSE tiende a ser optimista. Para no seleccionar un modelo más complejo sin que exista una mejora real, se utiliza la regla de un error estándar (Breiman et al., 1984; Hastie et al., 2009), que selecciona el modelo más simple que cumple:

$$
\text{RMSE}_j \le \text{RMSE}_{\min} + \frac{s_{\min}}{\sqrt{k}}
\tag{7}
$$

donde $\text{RMSE}_j$ es el RMSE del modelo $j$, $\text{RMSE}_{\min}$ el menor de todos, $s_{\min}$ la desviación estándar del RMSE de ese mejor modelo entre folds y $k = 5$. El lado derecho de la ecuación es el umbral de selección.

El término $s_{\min}/\sqrt{k}$ es el error estándar del RMSE del mejor modelo, es decir, la incertidumbre de ese promedio. Los candidatos por debajo del umbral no se pueden distinguir del mejor con los datos disponibles. Entre ellos se prefiere el más simple, porque tiene menos parámetros que se ajusten al ruido y cambia menos al reentrenarlo, por lo que su error con datos nuevos es más predecible. Esta regla es una heurística: usar un error estándar es una convención, igual que usar el 95 % en un intervalo de confianza.

Los candidatos son las 8 regresiones lineales con la temperatura del pavimento (Figura 7) y las 28 redes neuronales (Figura 10). Se consideran más simples las regresiones lineales que las redes y, entre las redes, las que tienen menos parámetros (pesos y sesgos); en caso de empate se elige la de menor RMSE. La regla se aplica en cada modo (Figura 12, Tabla 8).

---

## Celda 58 — sección: 6.1 Selección con la regla de un error estándar

En los tres modos, la mejor regresión lineal queda por encima del umbral, por lo que se selecciona una red neuronal (Figura 12, Tabla 8):

- **$f_1$:** el menor RMSE es el de la red de tres capas de 50 neuronas (0.0298 Hz). Como su error varía bastante entre folds, el umbral queda en 0.0333 Hz y por debajo de él hay 14 redes; la más simple es la de dos capas de 30 neuronas (0.0328 Hz). La mejor regresión lineal (0.0367 Hz) queda por encima del umbral.
- **$f_2$:** el menor RMSE es el de la red de dos capas de 100 neuronas (0.0595 Hz) y el umbral queda en 0.0611 Hz. Por debajo del umbral hay 6 redes; la más simple es la de dos capas de 50 neuronas (0.0609 Hz). La mejor regresión lineal (0.0622 Hz) queda por encima del umbral.
- **$f_3$:** el menor RMSE es el de la red de tres capas de 50 neuronas (0.1036 Hz) y el umbral queda en 0.1064 Hz. Por debajo del umbral hay 10 redes; la más simple es la de tres capas de 30 neuronas (0.1046 Hz). La mejor regresión lineal (0.1142 Hz) queda por encima del umbral.

Los modelos seleccionados se resumen en la Tabla 9.

**Tabla 9.** Modelo seleccionado para cada modo.

| Modo | Modelo | Variables de entrada | Hiperparámetros | RMSE de validación (Hz) |
|---|---|---|---|---|
| $f_1$ | Red neuronal | $T_\text{pav}$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$, $\sqrt{I}$ | Dos capas de 30, `alpha` = 0.01 | 0.0328 |
| $f_2$ | Red neuronal | $T_\text{pav}$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$, $\sqrt{I}$ | Dos capas de 50, `alpha` = 0.0001 | 0.0609 |
| $f_3$ | Red neuronal | $T_\text{pav}$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$, $\sqrt{I}$ | Tres capas de 30, `alpha` = 0.01 | 0.1046 |

---

## Celda 59 — sección: 6.2 Evaluación de los modelos con los conjuntos de prueba

### 6.2 Evaluación de los modelos con los conjuntos de prueba

Cada modelo de la Tabla 9 se ajusta con todo el entrenamiento y se usa para predecir las mediciones válidas de los tres bloques de prueba. Sus residuos se comparan con los residuos fuera del fold del entrenamiento (Tabla 10, Figura 13).

---

## Celda 63 — sección: 6.2 Evaluación de los modelos con los conjuntos de prueba

En la prueba de invierno del puente sano, el RMSE es menor que el de validación en $f_1$ y $f_2$ (0.023 y 0.050 Hz, frente a 0.033 y 0.061 Hz) y algo mayor en $f_3$ (0.117 frente a 0.105 Hz), con medias de 0.015 a 0.026 Hz (Tabla 10, Figura 13). Es decir, los modelos mantienen su precisión con mediciones que no vieron durante el entrenamiento, por lo que no hay indicios de sobreajuste.

En la prueba de verano, el RMSE de $f_3$ es menor que el de validación (0.089 Hz), pero los de $f_1$ y $f_2$ son mayores (0.041 y 0.076 Hz). En $f_2$, esto se debe a que los residuos quedan desplazados hacia abajo (media de −0.068 Hz, aproximadamente una desviación estándar) por una causa no identificada, aunque su dispersión es menor que en el entrenamiento (Figura 13b). En $f_1$, el aumento se debe a varias horas seguidas del 15-07-1998 y del 16-07-1998 con residuos muy negativos, que también aparecen en $f_3$ (hasta −0.33 Hz en $f_1$ y −0.48 Hz en $f_3$).

Con el puente dañado, $f_2$ es el modo más sensible: sus residuos bajan por escalones hasta −0.5 Hz (media de −0.411 Hz, unas 6.8 desviaciones estándar), mientras que los de $f_1$ y $f_3$ bajan entre 1.6 y 1.8 desviaciones estándar.

---

## Celda 64 — sección: 7.1 Residuos del puente sano

---
<a id="sec7"></a>
## 7. Algoritmo de detección de daño

El algoritmo de detección combina los residuos de los tres modelos en un solo indicador y genera una alarma cuando este supera un límite. Se construye y se calibra solo con las mediciones de entrenamiento.

### 7.1 Residuos del puente sano

Se utilizan los residuos fuera del fold (Ec. 1) del modelo seleccionado para cada modo (sección 6.2). Como no se sabe de antemano qué modo cambiará con el daño, se utilizan los tres. Para combinarlos se analizan su escala, su correlación (Tabla 11) y su distribución (Figura 14).

---

## Celda 68 — sección: 7.2 Indicador: distancia de Mahalanobis

La desviación estándar de los residuos de $f_3$ es unas 3.2 veces la de $f_1$ (Tabla 11), por lo que, si se sumaran directamente, $f_3$ dominaría el indicador. Además, los residuos de los tres modos están algo correlacionados (de 0.27 a 0.39), porque en el entrenamiento hay episodios de varios días con residuos del mismo signo en los tres modos, en diciembre y febrero (Figura 13). Tampoco siguen una distribución normal: el centro es más estrecho y las colas más pesadas, y del 1.4 al 2.1 % de los residuos está a más de 3 desviaciones estándar, frente al 0.27 % de una distribución normal (Figura 14). Por esto, los tres residuos se combinan con la distancia de Mahalanobis.

### 7.2 Indicador: distancia de Mahalanobis

La distancia de Mahalanobis mide qué tan lejos está el vector de residuos de una medición del comportamiento del puente sano, en unidades de su variación y descontando la parte que los modos tienen en común:

$$
D_i^2 = \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)^\top \mathbf{S}^{-1} \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)
\tag{8}
$$

donde $\mathbf{r}_i = (r_{1,i}, r_{2,i}, r_{3,i})$ es el vector de residuos de la medición $i$ (Ec. 1), y $\bar{\mathbf{r}}$ y $\mathbf{S}$ son su media y su matriz de covarianza en el entrenamiento. Si los residuos fueran normales, $D^2$ del puente sano tendría media 3.

---

## Celda 70 — sección: 7.3 Suavizado en el tiempo (EWMA)

En el entrenamiento, $D^2$ tiene una media de 3.00, pero una mediana de 1.25 y un máximo de unos 101: casi todas las horas tienen un $D^2$ pequeño y unas pocas, aisladas, uno muy grande, que corresponden a los puntos aislados de la Figura 1. Un límite aplicado a cada hora daría alarma con esas horas aisladas, mientras que un daño real se mantiene en el tiempo. Por esto, $D^2$ se suaviza en el tiempo antes de compararlo con el límite.

### 7.3 Suavizado en el tiempo (EWMA)

Se calcula un promedio móvil exponencial (EWMA, *exponentially weighted moving average*) de $D^2$, medición por medición en orden de tiempo:

$$
Z_i = \lambda \, D_i^2 + (1 - \lambda) \, Z_{i-1}
\tag{9}
$$

donde $D_i^2$ es la distancia de Mahalanobis de la medición $i$ (Ec. 8), $Z_{i-1}$ el indicador de la medición anterior y $\lambda$ (entre 0 y 1) el peso de la medición actual, con $Z_1 = D_1^2$.

La medición de hace $k$ horas tiene un peso de $\lambda (1 - \lambda)^k$. Con un $\lambda$ grande, $Z$ reacciona rápido pero tiene más ruido; con un $\lambda$ pequeño, una hora anómala casi no lo afecta, pero responde más lento a un cambio. Con $\lambda = 1$, $Z = D^2$. El valor de $\lambda$ es un hiperparámetro y se prueban 1, 0.3, 0.1 y 0.05 (sección 7.5). La Tabla 12 muestra un ejemplo del cálculo.

**Tabla 12.** Ejemplo ilustrativo del cálculo de $Z$ (Ec. 9) con $\lambda = 0.1$ (valores supuestos, no del puente).

| Hora | $D^2$ | Cálculo | $Z$ |
|---|---|---|---|
| 1 | 1.0 | primera medición | 1.00 |
| 2 | 1.5 | 0.1 × 1.5 + 0.9 × 1.00 | 1.05 |
| 3 | 136 (hora anómala) | 0.1 × 136 + 0.9 × 1.05 | 14.5 |
| 4 | 1.2 | 0.1 × 1.2 + 0.9 × 14.5 | 13.2 |
| 5 | 20 (inicio de un cambio sostenido) | 0.1 × 20 + 0.9 × 13.2 | 13.9 |
| 6 | 20 | 0.1 × 20 + 0.9 × 13.9 | 14.5 |

Una hora anómala sube $Z$ de golpe y luego este baja poco a poco, mientras que un cambio sostenido lo lleva a un nuevo nivel y lo mantiene ahí.

---

## Celda 72 — sección: 7.5 Elección de $\lambda$ y del percentil

### 7.4 Límite de alarma

El límite de alarma $Z_\text{lím}$ es el percentil $p$ de los valores de $Z$ del entrenamiento: los valores se ordenan de menor a mayor y se toma el que está en la posición

$$
k = \frac{p}{100} \, (n - 1)
\tag{10}
$$

contando desde 0 e interpolando si $k$ no es entero, donde $n$ es el número de valores. Cada medición con $Z > Z_\text{lím}$ genera una alarma, de modo que, con el puente sano, $Z$ supera el límite en el $(100 - p)$ % de las horas. No se utiliza un límite teórico (chi-cuadrado) porque los residuos no son normales (Figura 14).

### 7.5 Elección de $\lambda$ y del percentil

El objetivo es detectar el daño lo antes posible con pocas falsas alarmas. Para elegir $\lambda$ y $p$ se comparan sus combinaciones en el entrenamiento (246 días) con dos medidas (Tabla 13):

- **Episodios de falsa alarma:** las alarmas separadas por menos de 24 h cuentan como un solo episodio (una inspección).
- **Horas para detectar un cambio de referencia:** $D^2$ pasa de la mediana del entrenamiento a su percentil 99 y se mantiene ahí. Es un cambio hipotético, que no usa datos del daño.

---

## Celda 75 — sección: 7.5 Elección de $\lambda$ y del percentil

Sin suavizado ($\lambda = 1$) hay de 25 a 53 episodios de falsa alarma en 246 días, es decir, de 3 a 7 al mes (Tabla 13). El suavizado los reduce mucho y casi no retrasa la detección: con $\lambda = 0.1$ y $p = 95$ hay 10 episodios, aproximadamente uno al mes, y el cambio de referencia se detecta en 3 horas. Con más suavizado o con un percentil más alto hay algo menos de episodios, pero la detección tarda más.

Se selecciona $\lambda = 0.1$ y el límite en el percentil 95 del entrenamiento, considerando aceptable un episodio de falsa alarma al mes; es la combinación que detecta más rápido entre las que cumplen esa condición (Figura 15).

---

## Celda 78 — sección: 7.6 Resumen del algoritmo

La mayoría de los valores de $Z$ del puente sano están entre 1 y 5, con una cola larga hacia valores altos que queda por encima del límite (Figura 15). Las alarmas del entrenamiento se agrupan en pocos episodios, todos en invierno: al inicio del monitoreo (10-11-1997, cuando $Z$ parte del $D^2$ de la primera medición) y en diciembre, enero y febrero.

### 7.6 Resumen del algoritmo

Para cada nueva medición, en orden de tiempo:

1. Calcular $T_\text{pav}$, sus medias de las últimas 6, 12, 24, 48, 72 y 168 h (Ec. 4) y la raíz del índice de congelamiento (Ec. 6).
2. Predecir $f_1$, $f_2$ y $f_3$ con los modelos de la Tabla 9 y calcular los tres residuos (Ec. 1).
3. Calcular $D^2$ con la media y la covarianza de los residuos del entrenamiento (Ec. 8).
4. Actualizar $Z$ con $\lambda = 0.1$ (Ec. 9).
5. Generar una alarma si $Z > Z_\text{lím}$, el percentil 95 de $Z$ en el entrenamiento (Ec. 10).

---

## Celda 79 — sección: 8.1 Falsas alarmas y retraso de la detección

---
<a id="sec8"></a>
## 8. Evaluación de la detección de daño

Con los modelos de la Tabla 9 y el algoritmo de la sección 7.6 ya fijos, el sistema se evalúa una sola vez con los tres bloques de prueba.

### 8.1 Falsas alarmas y retraso de la detección

El algoritmo (sección 7.6) se aplica a todas las mediciones válidas en orden de tiempo, como en un monitoreo continuo. Se analizan $D^2$ en cada bloque (Tabla 14, Figura 16), las falsas alarmas en los bloques del puente sano (Tabla 15) y el retraso de la primera alarma desde el primer descenso de la pila (Tabla 16, Figura 17).

---

## Celda 85 — sección: 8.2 Separación entre puente sano y dañado (curva ROC)

En la prueba de invierno, $D^2$ es similar al del entrenamiento (mediana de 1.42). En la prueba de verano, la mediana sube a 2.24 por el desplazamiento de $f_2$, y las horas del 15-07-1998 y del 16-07-1998 llegan a 138. Con daño, la mediana es 49, unas 39 veces la del entrenamiento, aunque en los primeros días $D^2$ está entre 10 y 30 (Tabla 14, Figura 16).

En la prueba de invierno hay 10 mediciones en alarma (3.1 %), agrupadas en un solo episodio, del 16-12-1997 al 17-12-1997 (Tabla 15). En la prueba de verano hay 39 mediciones en alarma (12.0 %), también en un solo episodio, del 15-07-1998 al 17-07-1998: el error de identificación de unas 8 horas del 15-07-1998 sube $Z$ hasta unos 45, y el indicador tarda unos dos días en volver por debajo del límite (Figura 17b).

Con daño, la primera alarma ocurre el 12-08-1998 a las 06:00, 16.8 h después del primer descenso de la pila, en la quinta medición con daño (entre las 14:00 del 11-08-1998 y las 02:00 del 12-08-1998 no hay mediciones). A partir de ahí, el 100 % de las mediciones con daño quedan en alarma (Tabla 16).

### 8.2 Separación entre puente sano y dañado (curva ROC)

Para evaluar el indicador independientemente del límite elegido se utiliza la curva ROC (*receiver operating characteristic*), que muestra, para cada límite posible, la fracción de mediciones con daño en alarma (tasa de detección) frente a la fracción de mediciones sanas de prueba en alarma (tasa de falsas alarmas). El área bajo la curva es:

$$
\text{AUC} = P\left(Z_\text{daño} > Z_\text{sano}\right)
\tag{11}
$$

donde $Z_\text{daño}$ y $Z_\text{sano}$ son los indicadores de una medición con daño y de una medición sana de prueba tomadas al azar. El AUC vale 1 si el indicador separa perfectamente ambos grupos y 0.5 si no los separa. Se calcula para $Z$ y para $D^2$ sin suavizar (Figura 18).

---

## Celda 88 — sección: 8.2 Separación entre puente sano y dañado (curva ROC)

El indicador separa casi perfectamente al puente sano del dañado: el AUC es 0.994 con $Z$ y 0.989 con $D^2$ (Figura 18). Con el límite elegido se detecta el 99.2 % de las mediciones con daño, con el 7.6 % de las mediciones sanas de prueba en alarma (49 de 644). Casi todas estas falsas alarmas pertenecen al episodio del 15-07-1998 al 17-07-1998, que proviene de un error de identificación de las frecuencias y no del efecto de la temperatura.

---

## Celda 89 — sección: 9.1 Comparación con la regresión lineal

---
<a id="sec9"></a>
## 9. Resultados y limitaciones

### 9.1 Comparación con la regresión lineal

Para cuantificar el aporte de la red neuronal, se repite el algoritmo (sección 7.6) con la mejor regresión lineal de cada modo (Tabla 6) en lugar de las redes, y se comparan la predicción y la detección (Tabla 17).

---

## Celda 92 — sección: 9.3 Limitaciones

La red neuronal tiene un menor error de validación en los tres modos (−11 % en $f_1$, −2 % en $f_2$ y −8 % en $f_3$) (Tabla 17). Sin embargo, la detección es igual con ambos: la primera alarma ocurre a las 16.8 h, el 99.2 % de las mediciones con daño quedan en alarma, el AUC es 0.993 y 0.994, y hay un solo episodio de falsa alarma en cada bloque del puente sano. Esto se debe a que el primer descenso de la pila baja el residuo de $f_2$ unos 0.41 Hz, unas 7 desviaciones estándar de cualquiera de los dos modelos; frente a un cambio de ese tamaño, la diferencia de precisión entre los modelos no influye en la detección.

### 9.2 Conclusiones

1. Las frecuencias naturales del puente sano dependen de la temperatura, con un quiebre en 0 °C, y de la temperatura de las horas anteriores. Con esas variables, una regresión lineal ya explica la mayor parte de su variación.
2. La red neuronal predice mejor que la regresión lineal en los tres modos y corrige la mayor parte del error con el frío intenso (sección 5.4).
3. El algoritmo propuesto (distancia de Mahalanobis, suavizado EWMA y límite en el percentil 95 del entrenamiento) detecta el primer descenso de la pila 16.8 h después de ocurrido, con un solo episodio de falsa alarma en cada bloque sano de prueba (AUC = 0.994).
4. Para este daño, la regresión lineal detecta igual que la red neuronal; la ventaja de la red está en la predicción de las frecuencias.

### 9.3 Limitaciones

- **Un solo daño, y de gran magnitud:** no se pudo comprobar si la mayor precisión de la red neuronal permite detectar daños más pequeños.
- **Daño solo en verano:** no se sabe cómo se comportaría la detección con daño en invierno, cuando los residuos tienen más dispersión.
- **Un solo invierno:** el entrenamiento tiene un solo invierno y la prueba de invierno solo tiene helada moderada (mínimo de −3.0 °C). No se evaluaron temperaturas fuera del rango del entrenamiento (−6.7 a 40.4 °C).
- **Desplazamiento en el verano sano:** $f_2$ queda unos 0.068 Hz por debajo de lo predicho, por una causa no identificada.
- **Errores de identificación:** el algoritmo no los distingue del daño; el del 15-07-1998 produce el único episodio de falsa alarma del verano.
- **Temperatura medida solo en la superficie:** las medias de las horas anteriores y el índice de congelamiento son aproximaciones del estado térmico del puente.
- **Límite por percentil:** con $p = 95$, el 5 % de las horas del entrenamiento quedan por encima del límite por construcción (10 episodios de falsa alarma en 246 días).
