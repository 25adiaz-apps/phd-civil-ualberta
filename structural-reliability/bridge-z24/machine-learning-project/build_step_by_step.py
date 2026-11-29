# Builds z24_step_by_step.ipynb (without outputs). After running it, execute the notebook:
#   python build_step_by_step.py
#   jupyter nbconvert --to notebook --execute --inplace z24_step_by_step.ipynb
import os

import nbformat as nbf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "z24_step_by_step.ipynb")

nb = nbf.v4.new_notebook()
cells = []


def md(s):
    cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))


def code(s):
    cells.append(nbf.v4.new_code_cell(s.strip("\n")))


md(r"""
# Z24: detección temprana de daño, paso a paso

Este notebook sigue el orden en que se tomaron las decisiones. Cada paso muestra un análisis y la decisión que sale de él.

**Objetivo:** detectar el daño del puente lo antes posible a partir de sus frecuencias naturales, sin confundir con daño los cambios que produce la temperatura.

**Principio:** todo se desarrolla como si no se tuviera información del daño, porque en un puente real solo se conoce el comportamiento del puente sano. Los datos con daño se usan solo para evaluar, al final.

**Índice**
1. [Frecuencias frente a la temperatura](#sec1)
2. [Preparación del daño](#sec2)
3. [División de los datos y validación](#sec3)
4. [Primer modelo: dos pendientes, una sobre 0 °C y otra bajo 0 °C](#sec4)
5. [¿Importa la temperatura de las horas anteriores?](#sec5)
6. [La historia de la temperatura en la regresión lineal](#sec6)
7. [Red neuronal](#sec7)
8. [Random forest](#sec8)
9. [Elección del modelo de cada modo](#sec9)
10. [Residuos en los bloques de prueba](#sec10)
11. [Un indicador con los tres residuos](#sec11)
12. [Suavizado en el tiempo y límite de alarma](#sec12)
13. [Evaluación con los bloques de prueba](#sec13)
""")

code(r'''
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import Markdown, display
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

# Fixed seed, so that any random result is always the same
SEED = 42
np.random.seed(SEED)

# Input files (in the parent folder, bridge-z24)
FREQUENCIES_FILE = "../results/ems_natural_frequencies.csv"
ENVIRONMENT_FILE = "../cache/ems_inventory.csv"

# Important dates
PREP_START = pd.Timestamp("1998-08-05")           # start of the installation of the pier lowering system
DAMAGE_START = pd.Timestamp("1998-08-11 13:15")   # first pier lowering

MODES = [1, 2, 3]


# Shows a table with its caption above it
def show_table(table, number, caption, decimals=3):
    display(Markdown(f"**Tabla {number}.** {caption}"))
    display(table.style.hide(axis="index").format(precision=decimals, na_rep="—"))


# Shows a figure with its caption below it
def show_figure(fig, number, caption):
    display(fig)
    plt.close(fig)
    display(Markdown(f"**Figura {number}.** {caption}"))
''')

# ---------------------------------------------------------------- 1
md(r"""
---
<a id="sec1"></a>
## 1. Frecuencias frente a la temperatura

**Datos:**
- Frecuencias de los modos 1, 2 y 3 ($f_1$, $f_2$, $f_3$), identificadas cada hora en `z24_natural_frequencies_ems.ipynb`.
- Temperatura del pavimento, $T$: promedio de los sensores TP1 y TP2 (TP3 no registró).
- Temperatura de la losa superior, $T_\text{losa}$: promedio de los sensores TDT2, TDT3, TDS1 y TDS2 (TDT1 no registró).
- Los códigos de error del registrador (valores de 100 °C o más) se dejan vacíos.

Solo se miran las mediciones del puente sano, antes del 05.08.1998.
""")

code(r'''
# 1. Frequencies and temperatures (pavement TP, upper slab TDT and TDS)
PAVEMENT_SENSORS = ["TP1", "TP2"]
SLAB_SENSORS = ["TDT2", "TDT3", "TDS1", "TDS2"]
frequencies = pd.read_csv(FREQUENCIES_FILE, parse_dates=["start"])
temperatures = pd.read_csv(ENVIRONMENT_FILE, usecols=["code"] + PAVEMENT_SENSORS + SLAB_SENSORS)

# 2. Error codes of the data logger (for example 3276.7) are replaced by NaN
for column in PAVEMENT_SENSORS + SLAB_SENSORS:
    temperatures.loc[temperatures[column].abs() >= 100, column] = np.nan

# 3. Pavement temperature (T) and slab temperature (T_slab)
temperatures["T"] = temperatures[PAVEMENT_SENSORS].mean(axis=1)
temperatures["T_slab"] = temperatures[SLAB_SENSORS].mean(axis=1)

# 4. One table with both, in time order
data = pd.merge(frequencies, temperatures[["code", "T", "T_slab"]], on="code", how="left")
data = data.sort_values("start").reset_index(drop=True)

# 5. Healthy bridge: measurements before the damage preparation
healthy = data[data["start"] < PREP_START]

correlation = healthy["T"].corr(healthy["T_slab"])
print(f"Healthy measurements: {len(healthy)}, from {healthy['start'].min():%d.%m.%Y} to {healthy['start'].max():%d.%m.%Y}")
print(f"Correlation between pavement and slab temperature: {correlation:.3f}")
print(f"Pavement: from {healthy['T'].min():.1f} to {healthy['T'].max():.1f} °C")
print(f"Slab: from {healthy['T_slab'].min():.1f} to {healthy['T_slab'].max():.1f} °C")
''')

md(r"""
Las dos temperaturas están muy correlacionadas, pero la losa tiene un rango menor: el pavimento recibe el sol directo y se calienta más. Las figuras de este paso usan la del pavimento; en el paso 4 se comparan las dos como entrada del modelo.
""")

code(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4))

axes[0].plot(healthy["T"], healthy["f1"], ".", markersize=2, alpha=0.4)
axes[1].plot(healthy["T"], healthy["f2"], ".", markersize=2, alpha=0.4)
axes[2].plot(healthy["T"], healthy["f3"], ".", markersize=2, alpha=0.4)

axes[0].set_ylabel("$f_1$ (Hz)")
axes[1].set_ylabel("$f_2$ (Hz)")
axes[2].set_ylabel("$f_3$ (Hz)")
axes[0].set_title("(a)", loc="left")
axes[1].set_title("(b)", loc="left")
axes[2].set_title("(c)", loc="left")
for ax in axes:
    ax.axvline(0, color="gray", linestyle="--")     # 0 °C
    ax.set_xlabel("Temperatura del pavimento, $T$ (°C)")
    ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 1, "Frecuencia frente a la temperatura del pavimento, puente sano (10.11.1997 al 04.08.1998): "
            "(a) modo 1, (b) modo 2 y (c) modo 3. La línea discontinua marca 0 °C.")
''')

md(r"""
**Qué se ve:**

- **Sobre 0 °C:** las frecuencias bajan poco a poco al subir la temperatura ($f_1$, de unos 4.05 Hz a 0 °C a 3.90 Hz a 30 °C). $f_2$ casi no cambia.
- **Bajo 0 °C:** las tres suben con fuerza ($f_1$ hasta 4.4 Hz, $f_2$ hasta 5.8 Hz, $f_3$ hasta 11.2 Hz). El asfalto se congela y rigidiza el tablero.
- **Dispersión bajo 0 °C:** con la misma temperatura, la frecuencia cambia mucho (por ejemplo, $f_2$ entre 5.2 y 5.8 Hz a −2 °C). La temperatura del momento, sola, no explica esa dispersión.
- **Puntos aislados** lejos de la nube. Hipótesis: son errores de identificación de la frecuencia. Por ahora no se quita ninguno: en un monitoreo continuo tampoco se podrían revisar uno por uno.

**En resumen:** la relación no es lineal y tiene un quiebre en 0 °C.
""")

# ---------------------------------------------------------------- 2
md(r"""
---
<a id="sec2"></a>
## 2. Preparación del daño

Del 05.08.1998 al primer descenso de la pila (11.08.1998, 13:15) se instaló el sistema para bajarla: se cortaron tres tramos de la pila Koppigen y se reemplazaron por piezas de acero con gatos hidráulicos (Tabla 2 de `z24_modal_distributions.ipynb`). Son trabajos planificados, así que sus fechas se conocerían también en un puente real.

¿Cambiaron las frecuencias? Se marcan esas mediciones sobre la nube del puente sano (Figura 2) y en el tiempo (Figura 3).
""")

code(r'''
# Measurements of the damage preparation
preparation = data[(data["start"] >= PREP_START) & (data["start"] < DAMAGE_START)]
print(f"Preparation measurements: {len(preparation)}")

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for i in range(3):
    column = f"f{MODES[i]}"
    axes[i].plot(healthy["T"], healthy[column], ".", markersize=2, alpha=0.3, color="tab:blue", label="Puente sano")
    axes[i].plot(preparation["T"], preparation[column], ".", markersize=4, color="tab:orange",
                 label="Preparación del daño")
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].set_xlabel("Temperatura del pavimento, $T$ (°C)")
    axes[i].set_ylabel(f"$f_{MODES[i]}$ (Hz)")
    axes[i].set_title(["(a)", "(b)", "(c)"][i], loc="left")
    axes[i].grid(alpha=0.3)
axes[0].legend(markerscale=3, fontsize=8)

fig.tight_layout()
show_figure(fig, 2, "Mediciones de la preparación del daño (naranja, 05.08.1998 al 11.08.1998, 13:15) sobre las del "
            "puente sano (azul): (a) modo 1, (b) modo 2 y (c) modo 3.")
''')

code(r'''
# Three weeks before the preparation and the preparation itself
window = data[(data["start"] >= pd.Timestamp("1998-07-15")) & (data["start"] < DAMAGE_START)]

fig, axes = plt.subplots(4, 1, figsize=(12, 9), sharex=True)
axes[0].plot(window["start"], window["T"], ".", markersize=2)
axes[1].plot(window["start"], window["f1"], ".", markersize=2)
axes[2].plot(window["start"], window["f2"], ".", markersize=2)
axes[3].plot(window["start"], window["f3"], ".", markersize=2)

axes[0].set_ylabel("$T$ (°C)")
axes[1].set_ylabel("$f_1$ (Hz)")
axes[2].set_ylabel("$f_2$ (Hz)")
axes[3].set_ylabel("$f_3$ (Hz)")
labels = ["(a)", "(b)", "(c)", "(d)"]
for i in range(4):
    axes[i].axvspan(PREP_START, DAMAGE_START, color="tab:orange", alpha=0.2)    # preparation
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 3, "Del 15.07.1998 al primer descenso de la pila: (a) temperatura del pavimento, (b) $f_1$, (c) $f_2$ "
            "y (d) $f_3$. La franja naranja es la preparación del daño.")
''')

md(r"""
Para medirlo, se comparan las frecuencias con temperaturas parecidas: las mediciones entre 20 y 35 °C del puente sano y de la preparación.
""")

code(r'''
# Median frequency of the healthy bridge and of the preparation, both between 20 and 35 °C
healthy_warm = healthy[(healthy["T"] >= 20) & (healthy["T"] <= 35)]
preparation_warm = preparation[(preparation["T"] >= 20) & (preparation["T"] <= 35)]

rows = []
for mode in MODES:
    column = f"f{mode}"
    healthy_median = healthy_warm[column].median()
    preparation_median = preparation_warm[column].median()
    rows.append({
        "Modo": mode,
        "Puente sano (Hz)": healthy_median,
        "Preparación (Hz)": preparation_median,
        "Cambio (%)": 100 * (preparation_median - healthy_median) / healthy_median,
    })
print(f"Measurements between 20 and 35 °C: healthy {len(healthy_warm)}, preparation {len(preparation_warm)}")
show_table(pd.DataFrame(rows), 1, "Mediana de la frecuencia con temperatura del pavimento entre 20 y 35 °C: puente "
           "sano y preparación del daño.")
''')

md(r"""
**Qué se ve:**

- **$f_2$** baja el mismo 05.08 y se queda debajo de la nube del puente sano durante toda la preparación: −4.7 % a la misma temperatura (Tabla 1, Figura 3c).
- **$f_1$ y $f_3$** suben durante cerca de un día (06–07.08, hasta 4.2 y 10.7 Hz) y después vuelven cerca de sus valores sanos (Figura 3b y 3d).
- Un aumento de masa solo bajaría las frecuencias. Que unas suban y otras bajen indica que cambiaron las **condiciones de apoyo de la pila** mientras se cortaba y se ponían los gatos.

**Decisión:** las 158 mediciones de la preparación no representan al puente sano ni al daño que se busca. Se **excluyen del entrenamiento, de la validación y de la prueba**.
""")

# ---------------------------------------------------------------- 3
md(r"""
---
<a id="sec3"></a>
## 3. División de los datos y validación

### 3.1 Bloques de entrenamiento y de prueba

El método se tiene que probar en dos situaciones: con el puente sano, donde no debe indicar daño, y con el puente dañado, donde debe indicarlo lo antes posible. Se reservan tres bloques de prueba:

- **Puente sano, verano:** las 3 semanas anteriores a la preparación (15.07 al 04.08.1998). El daño empieza el 11.08.1998, en verano, así que este bloque prueba el puente sano en las mismas condiciones.
- **Puente sano, invierno:** dos semanas con helada, para probar el puente sano también bajo 0 °C. Las semanas se eligen abajo.
- **Puente dañado:** desde el primer descenso de la pila (11.08.1998).

El resto, hasta el 14.07.1998, es el **entrenamiento**.

Se quitan también las mediciones sin alguna frecuencia o sin temperatura: sin frecuencia no hay nada que comparar, y sin temperatura no se puede predecir.

**¿Qué dos semanas de invierno?** Hay pocas mediciones bajo 0 °C, y cada una que se va a la prueba se le quita al entrenamiento. Se comparan tres pares de semanas con helada moderada seguida de deshielo. Ninguno incluye la helada más fría, para que la prueba quede dentro del rango de temperatura del entrenamiento.
""")

code(r'''
TEST_START = pd.Timestamp("1998-07-15")           # start of the healthy test block in summer

# 1. Complete measurements: the three frequencies and the two temperatures
complete = (data["f1"].notna() & data["f2"].notna() & data["f3"].notna()
            & data["T"].notna() & data["T_slab"].notna())

# 2. Complete measurements before the summer test
before_summer = data[complete & (data["start"] < TEST_START)]

# 3. Candidate two-week periods: name, first day, day after the last day
CANDIDATES = [
    ("01.12 al 14.12.1997", "1997-12-01", "1997-12-15"),
    ("15.12 al 28.12.1997", "1997-12-15", "1997-12-29"),
    ("12.01 al 25.01.1998", "1998-01-12", "1998-01-26"),
]

# 4. Frost in the test and frost left for training, for each candidate
rows = []
for name, first_day, end_day in CANDIDATES:
    in_test = (before_summer["start"] >= pd.Timestamp(first_day)) & (before_summer["start"] < pd.Timestamp(end_day))
    test = before_summer[in_test]
    rest = before_summer[~in_test]
    rows.append({
        "Semanas": name,
        "Mediciones válidas": len(test),
        "Bajo 0 °C en la prueba": (test["T"] < 0).sum(),
        "T mínima (°C)": test["T"].min(),
        "T máxima (°C)": test["T"].max(),
        "Bajo 0 °C en el entrenamiento": (rest["T"] < 0).sum(),
    })
show_table(pd.DataFrame(rows), 2, "Pares de semanas candidatos para la prueba de invierno: mediciones válidas, "
           "mediciones bajo 0 °C, rango de temperatura del pavimento y mediciones bajo 0 °C que quedarían en el "
           "entrenamiento.", decimals=1)
''')

md(r"""
- Los tres pares tienen helada, entre −3.9 y 7.7 °C, dentro del rango del entrenamiento.
- Con el 01.12 o el 12.01, la prueba tendría más helada (152 y 144 mediciones bajo 0 °C), pero al entrenamiento le quedarían 573 y 581.
- Con el 15.12, la prueba tiene menos helada (82 mediciones, más el deshielo que le sigue) y al entrenamiento le quedan 643.

**Decisión:** la prueba de invierno va del **15.12 al 28.12.1997**. Deja más helada para ajustar los modelos y aun así prueba el puente sano bajo 0 °C.
""")

code(r'''
WINTER_TEST_START = pd.Timestamp("1997-12-15")    # healthy test block in winter (two weeks)
WINTER_TEST_END = pd.Timestamp("1997-12-29")      # day after the last day


# 1. Time block of each measurement
def get_block(date):
    if date >= WINTER_TEST_START and date < WINTER_TEST_END:
        return "Prueba, puente sano (invierno)"
    elif date < TEST_START:
        return "Entrenamiento"
    elif date < PREP_START:
        return "Prueba, puente sano (verano)"
    elif date < DAMAGE_START:
        return "Preparación del daño"
    else:
        return "Prueba, con daño"


data["block"] = data["start"].apply(get_block)

# 2. Valid measurements: complete and not in the preparation
data["valid"] = complete & (data["block"] != "Preparación del daño")

# 3. Table of the blocks
BLOCK_USE = {
    "Entrenamiento": "Ajustar y comparar los modelos",
    "Prueba, puente sano (invierno)": "Solo evaluación: no debe indicar daño",
    "Prueba, puente sano (verano)": "Solo evaluación: no debe indicar daño",
    "Preparación del daño": "Excluida (paso 2)",
    "Prueba, con daño": "Solo evaluación: cuánto tarda en detectar",
}
rows = []
for block in BLOCK_USE:
    block_data = data[data["block"] == block]
    valid_data = block_data[block_data["valid"]]
    rows.append({
        "Bloque": block,
        "Desde": block_data["start"].min().strftime("%d.%m.%Y"),
        "Hasta": block_data["start"].max().strftime("%d.%m.%Y"),
        "Mediciones": len(block_data),
        "Válidas": len(valid_data),
        "T mínima (°C)": valid_data["T"].min(),
        "T máxima (°C)": valid_data["T"].max(),
        "Uso": BLOCK_USE[block],
    })
show_table(pd.DataFrame(rows), 3, "Bloques de tiempo: fechas, mediciones, mediciones válidas, rango de temperatura "
           "del pavimento de las mediciones válidas y uso.", decimals=1)
''')

code(r'''
COLORS = {"Entrenamiento": "tab:blue", "Prueba, puente sano (invierno)": "tab:purple",
          "Prueba, puente sano (verano)": "tab:green",
          "Preparación del daño": "tab:orange", "Prueba, con daño": "tab:red"}

fig, ax = plt.subplots(figsize=(12, 3.5))
for block in BLOCK_USE:
    block_data = data[data["block"] == block]
    ax.plot(block_data["start"], block_data["T"], ".", markersize=1.5, color=COLORS[block], label=block)
ax.axhline(0, color="gray", linestyle="--")
ax.set_ylabel("$T$ (°C)")
ax.legend(markerscale=6, fontsize=8, loc="upper left")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 4, "Temperatura del pavimento del 10.11.1997 al 10.09.1998, por bloque. La línea discontinua marca "
            "0 °C.")
''')

md(r"""
**Qué se ve:**

- El entrenamiento va de noviembre a mediados de julio, con un vacío sin datos en mayo, y cubre de −6.7 a 40.4 °C (Figura 4).
- La prueba de invierno va de −3.0 a 7.7 °C y las de verano de 14.0 a 39.5 °C, todas dentro del rango del entrenamiento (Tabla 3).
- Con la losa, el entrenamiento llega a 30.6 °C. Solo 4 mediciones de prueba lo superan, por menos de 1.2 °C (1 del verano sano y 3 con daño).
- **Limitaciones:** la prueba de invierno solo tiene helada moderada, y el daño solo se puede probar en verano.

### 3.2 ¿Por qué no un k-fold aleatorio?

Para comparar modelos sin tocar la prueba se usa **validación cruzada de $k$ folds**: el entrenamiento se divide en $k$ partes (folds); cada fold se predice con un modelo ajustado con los otros $k-1$, y el error se mide en las predicciones de todos los folds.

En un k-fold aleatorio, cada medición queda en un fold al azar. El problema es que las mediciones son cada hora y una hora se parece mucho a la anterior. Se comprueba prediciendo cada frecuencia con el valor de la hora anterior, sin ningún modelo:
""")

code(r'''
training = data[(data["block"] == "Entrenamiento") & data["valid"]].copy()

# Hours between each measurement and the previous one
hours_since_previous = training["start"].diff().dt.total_seconds() / 3600
consecutive = hours_since_previous <= 1.5

rows = []
for mode in MODES:
    column = f"f{mode}"
    change = training[column].diff()[consecutive]          # frequency minus the one of the previous hour
    rows.append({
        "Modo": mode,
        "Desviación estándar de la frecuencia (Hz)": training[column].std(),
        "Error al copiar la hora anterior (Hz)": np.sqrt(np.mean(change ** 2)),
    })
show_table(pd.DataFrame(rows), 4, "Variación de cada frecuencia en el entrenamiento y error (raíz del error "
           "cuadrático medio) al predecirla con la medición de la hora anterior.")
''')

md(r"""
- Copiar la hora anterior ya da un error de 0.025 Hz en $f_1$, la cuarta parte de su variación (0.099 Hz).
- En un k-fold aleatorio, casi toda medición de validación tiene a su vecina en el entrenamiento. El error medido sería el de copiar a la vecina, no el de predecir días que el modelo no ha visto. Sería **optimista**.

**Decisión:** los folds se forman con **bloques de tiempo**, no con mediciones sueltas.

### 3.3 Tamaño del bloque

El bloque tiene que ser más largo que los episodios de helada, para no partirlos entre entrenamiento y validación, pero lo bastante corto para que todos los folds tengan helada.
""")

code(r'''
# 1. Frost episodes: consecutive measurements with T below 0 °C (all training measurements, in time order)
training_all = data[data["block"] == "Entrenamiento"]
episode_hours = []
episode_start = None
previous_start = None
for _, row in training_all.iterrows():
    if row["T"] < 0:
        if episode_start is None:
            episode_start = row["start"]
        previous_start = row["start"]
    elif episode_start is not None:
        episode_hours.append((previous_start - episode_start).total_seconds() / 3600)
        episode_start = None
episode_hours = np.array(episode_hours)

print(f"Frost episodes in training: {len(episode_hours)}")
print(f"Longer than 1 day: {(episode_hours > 24).sum()}, longest: {episode_hours.max() / 24:.1f} days")
''')

md(r"""
Con bloques de un día, 7 episodios quedarían partidos. Las dos opciones razonables son semanas o meses, repartidos por turnos en $k = 5$ folds (bloque 0 → fold 1, bloque 1 → fold 2, ..., bloque 5 → fold 1). Se compara cuántas mediciones bajo 0 °C recibe cada fold:
""")

code(r'''
N_FOLDS = 5
first_date = training["start"].min().normalize()      # midnight of the first day (Monday 10.11.1997)

# 1. Weekly blocks: week counted from the first measurement
week = (training["start"] - first_date).dt.days // 7
training["fold"] = week % N_FOLDS + 1

# 2. Monthly blocks, for comparison: month counted from the first month
month = (training["start"].dt.year - first_date.year) * 12 + training["start"].dt.month - first_date.month
monthly_fold = month % N_FOLDS + 1

# 3. Measurements below 0 °C in each fold
below_zero = training["T"] < 0
rows = []
for fold in range(1, N_FOLDS + 1):
    rows.append({
        "Fold": fold,
        "Mediciones (semanas)": (training["fold"] == fold).sum(),
        "Bajo 0 °C (semanas)": ((training["fold"] == fold) & below_zero).sum(),
        "Mediciones (meses)": (monthly_fold == fold).sum(),
        "Bajo 0 °C (meses)": ((monthly_fold == fold) & below_zero).sum(),
    })
print(f"Weeks in training: {week.max() + 1}, months: {month.max() + 1}")
show_table(pd.DataFrame(rows), 5, "Mediciones válidas y mediciones bajo 0 °C de cada fold, con bloques de una "
           "semana y de un mes repartidos por turnos.")
''')

code(r'''
FOLD_COLORS = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]

fig, ax = plt.subplots(figsize=(12, 3.5))
for fold in range(1, N_FOLDS + 1):
    fold_data = training[training["fold"] == fold]
    ax.plot(fold_data["start"], fold_data["T"], ".", markersize=1.5, color=FOLD_COLORS[fold - 1], label=f"Fold {fold}")
ax.axhline(0, color="gray", linestyle="--")
ax.set_ylabel("$T$ (°C)")
ax.legend(markerscale=6, fontsize=8, ncol=5, loc="upper left")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 5, "Temperatura del pavimento en el entrenamiento, coloreada por fold (bloques de una semana "
            "repartidos por turnos). La línea discontinua marca 0 °C.")
''')

md(r"""
- **Con meses** (Tabla 5), la helada cae casi entera en los folds 2, 3 y 4. Los folds 1 y 5 casi no tienen mediciones bajo 0 °C, así que no medirían el error en invierno.
- **Con semanas**, todos los folds tienen entre 101 y 207 mediciones bajo 0 °C y entre 650 y 955 en total. Cada fold mezcla semanas de invierno y de verano (Figura 5).
- **Limitación:** el episodio más largo (8.6 días) y los que cruzan un cambio de semana sí quedan partidos.

**Decisión:** validación cruzada con **bloques de una semana repartidos por turnos en 5 folds**.

### 3.4 Métrica

Para cada modo $m$ y cada medición $i$, el **residuo** es la diferencia entre la frecuencia medida y la que predice el modelo:

$$
r_{m,i} = f_{m,i} - \hat{f}_{m,i}
\tag{1}
$$

donde $f_{m,i}$ es la frecuencia medida y $\hat{f}_{m,i}$ la predicha por un modelo ajustado sin el fold de la medición $i$.

El error del modelo es la **raíz del error cuadrático medio** (RMSE), en Hz:

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} r_{m,i}^2}
\tag{2}
$$

donde $n$ es el número de mediciones.

- Se calcula **por modo**, porque cada frecuencia tiene su propia escala (Tabla 4).
- Se calcula en total, **bajo 0 °C y sobre 0 °C**: la mayor dispersión está bajo 0 °C (Figura 1), pero esas mediciones son solo el 16 % del entrenamiento, así que el RMSE total escondería los errores de invierno.
""")

# ---------------------------------------------------------------- 4
md(r"""
---
<a id="sec4"></a>
## 4. Primer modelo: dos pendientes, una sobre 0 °C y otra bajo 0 °C

La Figura 1 mostró que la relación tiene un quiebre en 0 °C, así que una recta sola no sirve. El primer modelo es una regresión lineal con dos variables: la temperatura del momento y la **temperatura bajo cero**, $\min(T, 0)$, que vale $T$ cuando la temperatura es negativa y 0 cuando es positiva.

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0)
\tag{3}
$$

donde $\hat{f}_m$ es la frecuencia predicha del modo $m$, $T$ la temperatura, $\beta_0$ la frecuencia a 0 °C, $\beta_1$ la pendiente sobre 0 °C y $\beta_2$ el cambio de pendiente bajo 0 °C.

- Sobre 0 °C, $\min(T, 0) = 0$ y la pendiente es $\beta_1$.
- Bajo 0 °C, $\min(T, 0) = T$ y la pendiente es $\beta_1 + \beta_2$.

Se evalúa con la validación cruzada del paso 3 y se compara con una **referencia (media)**, que predice siempre la media de la frecuencia en los folds de ajuste. Cualquier modelo útil tiene que mejorarla.

La regresión se ajusta dos veces: con la temperatura del pavimento y con la de la losa. En las dos, "bajo 0 °C" se refiere al pavimento, para comparar las mismas mediciones.
""")

code(r'''
# 1. New variable: temperature below 0 °C (0 when the temperature is positive)
training["T_below_zero"] = np.minimum(training["T"], 0)
training["T_slab_below_zero"] = np.minimum(training["T_slab"], 0)


# 2. Week-blocked cross-validation (step 3): out-of-fold prediction of every training measurement
def cross_validate(model_name, features, mode):
    column = f"f{mode}"
    predictions = np.zeros(len(training))
    for fold in range(1, N_FOLDS + 1):
        is_validation = (training["fold"] == fold).to_numpy()
        fit_part = training[~is_validation]
        validation_part = training[is_validation]

        if model_name == "Media":
            predictions[is_validation] = fit_part[column].mean()
        else:
            model = LinearRegression()
            model.fit(fit_part[features], fit_part[column])
            predictions[is_validation] = model.predict(validation_part[features])
    return predictions


# 3. RMSE (Eq. 2)
def rmse(residuals):
    return np.sqrt(np.mean(residuals ** 2))


# 4. Residuals (Eq. 1) and RMSE of the three models in each mode
#    (label in the table, model, input variables, short name for the columns)
MODELS = [("Media", "Media", ["T"], "mean"),
          ("Dos pendientes, T del pavimento", "Lineal", ["T", "T_below_zero"], "pavement_2s"),
          ("Dos pendientes, T de la losa", "Lineal", ["T_slab", "T_slab_below_zero"], "slab_2s")]
rows = []
for mode in MODES:
    for model_label, model_name, features, short_name in MODELS:
        predictions = cross_validate(model_name, features, mode)
        residuals = training[f"f{mode}"] - predictions
        training[f"res_{short_name}_f{mode}"] = residuals
        rows.append({
            "Modo": mode,
            "Modelo": model_label,
            "RMSE total (Hz)": rmse(residuals),
            "RMSE bajo 0 °C (Hz)": rmse(residuals[below_zero]),
            "RMSE sobre 0 °C (Hz)": rmse(residuals[~below_zero]),
        })
show_table(pd.DataFrame(rows), 6, "RMSE (Ec. 2) de la validación cruzada por semanas: media y regresión lineal con "
           "dos pendientes (Ec. 3), con la temperatura del pavimento o de la losa.")
''')

code(r'''
# Slopes of the two-slope model (Eq. 3), fitted with all the training measurements
rows = []
for mode in MODES:
    for temperature_label, features in [("Pavimento", ["T", "T_below_zero"]),
                                        ("Losa", ["T_slab", "T_slab_below_zero"])]:
        model = LinearRegression()
        model.fit(training[features], training[f"f{mode}"])
        beta_1 = model.coef_[0]
        beta_2 = model.coef_[1]
        rows.append({
            "Modo": mode,
            "Temperatura": temperature_label,
            "β0 (Hz)": model.intercept_,
            "Pendiente sobre 0 °C, β1 (Hz/°C)": beta_1,
            "Pendiente bajo 0 °C, β1 + β2 (Hz/°C)": beta_1 + beta_2,
        })
show_table(pd.DataFrame(rows), 7, "Coeficientes del modelo de dos pendientes (Ec. 3) ajustado con todo el "
           "entrenamiento.", decimals=4)
''')

code(r'''
# Fitted lines of the two-slope model (Eq. 3) over the measurements
#    (temperature column, its below-zero column, axis label)
TEMPERATURES = [("T", "T_below_zero", "Temperatura del pavimento, $T$ (°C)"),
                ("T_slab", "T_slab_below_zero", "Temperatura de la losa, $T_\\mathrm{losa}$ (°C)")]
labels = ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)"]

fig, axes = plt.subplots(2, 3, figsize=(14, 7))
for row in range(2):
    temperature, below_name, xlabel = TEMPERATURES[row]

    # Temperatures where the lines are drawn
    grid = pd.DataFrame()
    grid[temperature] = np.linspace(training[temperature].min(), training[temperature].max(), 200)
    grid[below_name] = np.minimum(grid[temperature], 0)

    for i in range(3):
        column = f"f{MODES[i]}"
        two_slopes = LinearRegression()
        two_slopes.fit(training[[temperature, below_name]], training[column])

        ax = axes[row][i]
        ax.plot(training[temperature], training[column], ".", markersize=2, alpha=0.3, color="tab:gray")
        ax.plot(grid[temperature], two_slopes.predict(grid[[temperature, below_name]]), color="tab:red",
                label="Dos pendientes")
        ax.axvline(0, color="gray", linestyle="--")
        ax.set_xlabel(xlabel)
        ax.set_ylabel(f"$f_{MODES[i]}$ (Hz)")
        ax.set_title(labels[3 * row + i], loc="left")
        ax.grid(alpha=0.3)
axes[0][0].legend(fontsize=8)

fig.tight_layout()
show_figure(fig, 6, "Entrenamiento (gris) y recta ajustada con dos pendientes (Ec. 3, rojo): arriba con la "
            "temperatura del pavimento ((a) $f_1$, (b) $f_2$, (c) $f_3$) y abajo con la de la losa ((d) $f_1$, "
            "(e) $f_2$, (f) $f_3$). La línea discontinua marca 0 °C.")
''')

code(r'''
fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharey="col")

for i in range(3):
    mode = MODES[i]
    # Row 1: pavement temperature
    axes[0][i].plot(training["T"], training[f"res_pavement_2s_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[0][i].set_xlabel("Temperatura del pavimento, $T$ (°C)")
    # Row 2: slab temperature
    axes[1][i].plot(training["T_slab"], training[f"res_slab_2s_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[1][i].set_xlabel("Temperatura de la losa, $T_\\mathrm{losa}$ (°C)")
    for row in range(2):
        axes[row][i].axhline(0, color="black", linewidth=1)
        axes[row][i].axvline(0, color="gray", linestyle="--")
        axes[row][i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
        axes[row][i].grid(alpha=0.3)

for i in range(3):
    axes[0][i].set_title(labels[i], loc="left")
    axes[1][i].set_title(labels[3 + i], loc="left")

fig.tight_layout()
show_figure(fig, 7, "Residuos fuera del fold (Ec. 1) del modelo de dos pendientes (Ec. 3) frente a la temperatura: "
            "arriba con la del pavimento ((a) $f_1$, (b) $f_2$, (c) $f_3$) y abajo con la de la losa ((d) $f_1$, "
            "(e) $f_2$, (f) $f_3$). La línea discontinua marca 0 °C.")
''')

md(r"""
**Qué se ve:**

- **Mejora mucho sobre la media** (Tabla 6). Con el pavimento, el RMSE total pasa de 0.099 a 0.041 Hz en $f_1$, de 0.120 a 0.086 Hz en $f_2$ y de 0.250 a 0.121 Hz en $f_3$. Bajo 0 °C, de 0.208 a 0.081 Hz en $f_1$.
- **Bajo 0 °C la pendiente es mucho mayor** (Tabla 7): en $f_1$, −0.090 Hz/°C frente a −0.005 Hz/°C sobre 0 °C, unas 20 veces más. En $f_2$ incluso cambia de signo. El modelo sigue el quiebre en 0 °C (Figura 6).
- **Bajo 0 °C el error sigue siendo de dos a tres veces el de sobre 0 °C** (en $f_1$, 0.081 frente a 0.026 Hz).
- **Lo que queda en los residuos** (Figura 7):
  - Con las temperaturas más frías (bajo −3 °C), los residuos son negativos: la recta sigue subiendo, pero las frecuencias medidas se estabilizan.
  - Entre −2 y 3 °C quedan residuos positivos grandes (hasta 0.15 Hz en $f_1$ y 0.4 Hz en $f_2$ y $f_3$): con la misma temperatura cerca de 0 °C, unas veces el puente está mucho más rígido que otras.
- **Losa frente a pavimento:** la losa es apenas mejor (0.001 a 0.005 Hz) y los residuos tienen la misma forma con las dos.

**Qué le falta al modelo:** cerca de 0 °C, la temperatura del momento no distingue un puente rígido de uno que no lo está. A la misma entrada le corresponden frecuencias distintas, así que ningún modelo que use solo la temperatura del momento puede corregirlo.
""")

# ---------------------------------------------------------------- 5
md(r"""
---
<a id="sec5"></a>
## 5. ¿Importa la temperatura de las horas anteriores?

**Hipótesis:** el puente no cambia de temperatura al mismo ritmo que la superficie del pavimento. Si viene de varios días de helada, el asfalto y la estructura siguen fríos y rígidos aunque el pavimento ya esté cerca de 0 °C. Si viene de días templados, está menos rígido con la misma temperatura.

Si es cierto, cerca de 0 °C el residuo del modelo de dos pendientes (paso 4) debería ser mayor cuanto más fría haya sido la temperatura de las horas anteriores.

Una medida simple de esa historia es la **temperatura media de las últimas $w$ horas**:

$$
\bar{T}_{w,i} = \frac{1}{n_{w,i}} \sum_{j\,:\; t_i - w < t_j \le t_i} T_j
\tag{4}
$$

donde $T_j$ es la temperatura de la medición $j$, $t_j$ su hora y $n_{w,i}$ el número de mediciones con temperatura en las últimas $w$ horas.

- Usa solo la medición actual y las anteriores, así que se puede calcular mientras se monitorea.
- Se calcula con todas las mediciones que tienen temperatura, aunque no tengan frecuencia, porque solo hace falta la temperatura.
- Se calcula igual con la temperatura de la losa.

Se empieza con un día ($w = 24$ h) y con las mediciones cercanas a 0 °C, entre −2 y 3 °C, donde el paso 4 dejó los residuos grandes.
""")

code(r'''
# 1. Mean temperature of the last w hours (Eq. 4), with all the measurements in time order
WINDOWS = [6, 12, 24, 48, 72, 168]
for w in WINDOWS:
    data[f"T_mean_{w}h"] = data.rolling(f"{w}h", on="start")["T"].mean()
    data[f"T_slab_mean_{w}h"] = data.rolling(f"{w}h", on="start")["T_slab"].mean()

    # Same values for the training measurements (training keeps the row labels of data)
    training[f"T_mean_{w}h"] = data.loc[training.index, f"T_mean_{w}h"]
    training[f"T_slab_mean_{w}h"] = data.loc[training.index, f"T_slab_mean_{w}h"]

# 2. Training measurements near 0 °C (from -2 to 3 °C), with each temperature
near_zero_pavement = (training["T"] >= -2) & (training["T"] <= 3)
near_zero_slab = (training["T_slab"] >= -2) & (training["T_slab"] <= 3)
print(f"Measurements near 0 °C: pavement {near_zero_pavement.sum()}, slab {near_zero_slab.sum()}")
''')

code(r'''
near_pavement = training[near_zero_pavement]
near_slab = training[near_zero_slab]

fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharey="col")
for i in range(3):
    mode = MODES[i]
    # Row 1: pavement temperature
    axes[0][i].plot(near_pavement["T_mean_24h"], near_pavement[f"res_pavement_2s_f{mode}"], ".",
                    markersize=3, alpha=0.5)
    axes[0][i].set_xlabel("Media de las últimas 24 h, pavimento, $\\bar{T}_{24}$ (°C)")
    # Row 2: slab temperature
    axes[1][i].plot(near_slab["T_slab_mean_24h"], near_slab[f"res_slab_2s_f{mode}"], ".",
                    markersize=3, alpha=0.5)
    axes[1][i].set_xlabel("Media de las últimas 24 h, losa (°C)")
    for row in range(2):
        axes[row][i].axhline(0, color="black", linewidth=1)
        axes[row][i].axvline(0, color="gray", linestyle="--")
        axes[row][i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
        axes[row][i].grid(alpha=0.3)

for i in range(3):
    axes[0][i].set_title(labels[i], loc="left")
    axes[1][i].set_title(labels[3 + i], loc="left")

fig.tight_layout()
show_figure(fig, 8, "Residuos fuera del fold (Ec. 1) del modelo de dos pendientes (Ec. 3) de las mediciones con "
            "temperatura entre −2 y 3 °C, frente a la temperatura media de las últimas 24 h (Ec. 4): arriba con la "
            "del pavimento ((a) $f_1$, (b) $f_2$, (c) $f_3$) y abajo con la de la losa ((d) $f_1$, (e) $f_2$, "
            "(f) $f_3$). La línea discontinua marca 0 °C.")
''')

md(r"""
Para ver si el resultado depende de haber elegido un día, se repite con otras ventanas, desde 6 horas hasta una semana. Se mide la correlación entre el residuo y $\bar{T}_w$ en las mismas mediciones cercanas a 0 °C: si la hipótesis es cierta, debe ser negativa.
""")

code(r'''
# Correlation between the residual of the two-slope model and the mean of the last w hours, near 0 °C
rows = []
for temperature_label, prefix, short_name, near_data in [("Pavimento", "T", "pavement_2s", near_pavement),
                                                          ("Losa", "T_slab", "slab_2s", near_slab)]:
    for w in WINDOWS:
        row = {"Temperatura": temperature_label, "Ventana, w (h)": w}
        for mode in MODES:
            residuals = near_data[f"res_{short_name}_f{mode}"]
            row[f"f{mode}"] = residuals.corr(near_data[f"{prefix}_mean_{w}h"])
        rows.append(row)
show_table(pd.DataFrame(rows), 8, "Correlación entre el residuo del modelo de dos pendientes (Ec. 3) y la "
           "temperatura media de las últimas $w$ horas (Ec. 4), en las mediciones con temperatura entre −2 y 3 °C.",
           decimals=2)
''')

md(r"""
**Qué se ve:**

- **La hipótesis se cumple con el pavimento** (Figura 8a–c). Con la misma temperatura cerca de 0 °C, si la media de las últimas 24 h fue negativa, los residuos son casi siempre positivos (en $f_1$, hasta 0.15 Hz): el puente está más rígido de lo que predice el modelo. Si fue positiva, los residuos quedan alrededor de 0.
- **El efecto no es una recta:** los residuos suben cuando $\bar{T}_{24}$ baja de 0 °C y casi no cambian sobre 0 °C. Es un quiebre parecido al del paso 4.
- **La correlación es negativa en todos los casos** (Tabla 8), como pide la hipótesis, y crece con ventanas más largas. En $f_2$ pasa de −0.13 con 6 h a −0.51 con una semana: lo que más importa en $f_2$ es si el puente viene de varios días de helada, no solo del día anterior.
- **Con la losa la relación es más débil** (Figura 8d–f; Tabla 8, de −0.02 a −0.46). Una posible explicación es que la losa ya cambia de temperatura con retraso, así que su valor actual ya contiene parte de la historia.
- **No lo explica todo:** en $f_2$ (Figura 8b) hay mediciones con $\bar{T}_{24}$ entre −2 y 0 °C y residuo cercano a 0, junto a otras con residuo de 0.2 a 0.3 Hz.

**Decisión:** el modelo necesita la **historia de la temperatura**, no solo la temperatura del momento. Falta decidir cómo entra al modelo: qué ventanas usar y con qué forma, porque el efecto tiene un quiebre en 0 °C.
""")

# ---------------------------------------------------------------- 6
md(r"""
---
<a id="sec6"></a>
## 6. La historia de la temperatura en la regresión lineal

### 6.1 ¿Qué ventanas?

El paso 5 mostró que el efecto de la historia tiene un quiebre en 0 °C. Se le da la misma forma que a la temperatura del momento en el paso 4: la media de las últimas $w$ horas y su parte bajo cero.

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0) + \beta_3 \, \bar{T}_w + \beta_4 \, \min(\bar{T}_w, 0)
\tag{5}
$$

donde $\bar{T}_w$ es la media de las últimas $w$ horas (Ec. 4), $\beta_3$ su pendiente y $\beta_4$ el cambio de esa pendiente cuando la media es negativa.

No se sabe qué ventana conviene. Se prueba cada una por separado y todas juntas (un par de términos por ventana), con las dos temperaturas.
""")

code(r'''
# 1. History below 0 °C: min(mean of the last w hours, 0), with each temperature
for w in WINDOWS:
    training[f"T_mean_{w}h_below_zero"] = np.minimum(training[f"T_mean_{w}h"], 0)
    training[f"T_slab_mean_{w}h_below_zero"] = np.minimum(training[f"T_slab_mean_{w}h"], 0)


# 2. Input variables: two slopes (step 4) plus the history of the given windows (Eq. 5)
def linear_features(prefix, windows):
    features = [prefix, f"{prefix}_below_zero"]
    for w in windows:
        features.append(f"{prefix}_mean_{w}h")
        features.append(f"{prefix}_mean_{w}h_below_zero")
    return features


# 3. Options: no history (step 4), one window, all the windows
OPTIONS = [("Dos pendientes (paso 4)", [])]
for w in WINDOWS:
    OPTIONS.append((f"+ ventana de {w} h", [w]))
OPTIONS.append(("+ todas las ventanas", WINDOWS))

# 4. Validation RMSE (Eq. 2) of each option, in each mode and with each temperature
TEMPERATURE_PREFIXES = [("Pavimento", "T"), ("Losa", "T_slab")]
rows = []
for temperature_label, prefix in TEMPERATURE_PREFIXES:
    for option_label, windows in OPTIONS:
        row = {"Temperatura": temperature_label, "Variables": option_label}
        for mode in MODES:
            predictions = cross_validate("Lineal", linear_features(prefix, windows), mode)
            row[f"RMSE f{mode} (Hz)"] = rmse(training[f"f{mode}"] - predictions)
        rows.append(row)
linear_table = pd.DataFrame(rows)
show_table(linear_table, 9, "RMSE total (Ec. 2) de la validación cruzada por semanas de la regresión lineal con "
           "dos pendientes (Ec. 3) más la historia de la temperatura (Ec. 5), con cada ventana o con todas.",
           decimals=4)
''')

code(r'''
# Best option of each mode with the pavement temperature (Table 10), without the two-slope model
best_linear = {}
for mode in MODES:
    column = f"RMSE f{mode} (Hz)"
    pavement_rows = linear_table[(linear_table["Temperatura"] == "Pavimento")
                                 & (linear_table["Variables"] != "Dos pendientes (paso 4)")]
    best_row = pavement_rows.loc[pavement_rows[column].idxmin()]
    for option_label, windows in OPTIONS:
        if option_label == best_row["Variables"]:
            best_linear[mode] = (option_label, windows)

    # Out-of-fold residuals (Eq. 1) of that option
    predictions = cross_validate("Lineal", linear_features("T", best_linear[mode][1]), mode)
    training[f"res_linear_history_f{mode}"] = training[f"f{mode}"] - predictions

# Mean residual of the coldest measurements (below -3 °C)
coldest = training["T"] < -3
print(f"Measurements below -3 °C: {coldest.sum()}")
for mode in MODES:
    mean_residual = training.loc[coldest, f"res_linear_history_f{mode}"].mean()
    print(f"f{mode}: best option '{best_linear[mode][0]}', mean residual below -3 °C = {mean_residual:+.3f} Hz")

fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T"], training[f"res_linear_history_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 9, "Residuos fuera del fold (Ec. 1) de la mejor regresión lineal con historia de cada modo "
            "(Tabla 9, pavimento) frente a la temperatura: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua "
            "marca 0 °C y la punteada −3 °C.")
''')

md(r"""
**Qué se ve:**

- **La historia mejora la regresión lineal** (Tabla 9, pavimento). El RMSE de $f_2$ baja de 0.0856 a 0.0622 Hz (−27 %) con todas las ventanas. En $f_1$ y $f_3$ la mejora es menor: de 0.0406 a 0.0367 Hz (−10 %) y de 0.1213 a 0.1142 Hz (−6 %), con 72 h.
- **Cada modo pide otra ventana:** $f_1$ casi lo mismo con 24, 48 o 72 h; $f_2$ con una semana o todas; $f_3$ con 72 h.
- **Pavimento frente a losa:** con la historia, el pavimento es mejor o igual en los tres modos (mejor opción: $f_1$ 0.0367 frente a 0.0369 Hz, $f_2$ 0.0622 frente a 0.0634 Hz, $f_3$ 0.1142 frente a 0.1172 Hz). La ventaja de la losa en el paso 4 era pequeña; la historia del pavimento da más información.
- **Lo que queda en los residuos** (Figura 9):
  - **Bajo −3 °C** (74 mediciones), los residuos son negativos: en promedio −0.102 Hz en $f_1$, −0.034 Hz en $f_2$ y −0.212 Hz en $f_3$. Las rectas siguen subiendo con el frío, pero las frecuencias medidas dejan de subir.
  - En $f_1$, los residuos suben con el calor sobre unos 25 °C (hasta +0.05 Hz a 40 °C): la relación también se curva en ese extremo.
  - Cerca de 0 °C sigue la dispersión.

**Decisión:** desde aquí se usa solo la **temperatura del pavimento**.
""")

md(r"""
### 6.2 ¿Frío acumulado?

**Hipótesis:** bajo 0 °C, la rigidez depende de cuánto se ha congelado el pavimento en profundidad, y eso depende del frío acumulado más que de una media. El frío acumulado se mide con el **índice de congelamiento**, en °C·h:

$$
I_i = \max\left(0,\; I_{i-1} - T_i \, \Delta t_i\right)
\tag{6}
$$

donde $I_i$ es el índice en la medición $i$, $T_i$ la temperatura del pavimento y $\Delta t_i$ las horas desde la medición anterior.

- Crece mientras la temperatura está bajo 0 °C, baja con el deshielo y nunca es negativo.
- Se calcula, como las medias, con todas las mediciones que tienen temperatura, en orden de tiempo.
- La profundidad congelada crece aproximadamente con $\sqrt{I}$ (ecuación de Stefan), así que se agrega $\sqrt{I}$ a la mejor regresión de cada modo (Tabla 9).
""")

code(r'''
# 1. Freezing index (Eq. 6), with all the measurements in time order
freezing_index = []
index_value = 0
previous_start = None
for _, row in data.iterrows():
    if previous_start is not None and not np.isnan(row["T"]):
        hours = (row["start"] - previous_start).total_seconds() / 3600
        index_value = max(0, index_value - row["T"] * hours)
    freezing_index.append(index_value)
    previous_start = row["start"]
data["freezing_index"] = freezing_index
training["sqrt_freezing_index"] = np.sqrt(data.loc[training.index, "freezing_index"])

# 2. Best linear option of each mode, without and with the square root of the index
rows = []
for mode in MODES:
    option_label, windows = best_linear[mode]
    features = linear_features("T", windows)
    for variables_label, model_features in [("Sin el índice", features),
                                            ("Con raíz del índice", features + ["sqrt_freezing_index"])]:
        residuals = training[f"f{mode}"] - cross_validate("Lineal", model_features, mode)
        rows.append({
            "Modo": mode,
            "Regresión (Tabla 9)": option_label,
            "Variables": variables_label,
            "RMSE total (Hz)": rmse(residuals),
            "RMSE bajo 0 °C (Hz)": rmse(residuals[below_zero]),
            "Residuo medio bajo −3 °C (Hz)": residuals[coldest].mean(),
        })
show_table(pd.DataFrame(rows), 10, "Mejor regresión lineal con historia de cada modo (Tabla 9, pavimento), sin y "
           "con la raíz del índice de congelamiento (Ec. 6): RMSE de la validación cruzada por semanas (Ec. 2) y "
           "residuo medio de las mediciones bajo −3 °C.", decimals=4)
''')

md(r"""
**Qué se ve** (Tabla 10):

- **La raíz del índice no mejora:** el RMSE empeora en $f_1$ (de 0.0367 a 0.0388 Hz) y en $f_3$ (de 0.1142 a 0.1166 Hz), y en $f_2$ casi no cambia (de 0.0622 a 0.0619 Hz).
- **Los residuos bajo −3 °C siguen negativos** en $f_1$ y $f_3$ (−0.105 y −0.219 Hz). El frío acumulado, con esta forma, no explica que las frecuencias dejen de subir.

**Decisión:** no se usa el índice de congelamiento. La hipótesis no se sostiene con estos datos.

**Qué le falta a la regresión lineal:**

1. Aplanarse con el frío más intenso (bajo −3 °C) y curvarse con el calor ($f_1$).
2. Hay que darle a mano la forma de cada término (el quiebre en 0 °C) y elegir la ventana de cada modo.

Un modelo que aprenda la forma por sí solo podría resolver las dos cosas.
""")

# ---------------------------------------------------------------- 7
md(r"""
---
<a id="sec7"></a>
## 7. Red neuronal

Una **red neuronal** (perceptrón multicapa) aprende la forma de la relación sin que se le indique. Cada neurona calcula una suma ponderada de sus entradas y le aplica una función de activación:

$$
z = g\left(b + \sum_{j} w_j \, x_j\right), \qquad g(u) = \max(0, u)
\tag{7}
$$

donde $x_j$ son las entradas de la neurona, $w_j$ sus pesos, $b$ su sesgo y $g$ la activación ReLU, que deja pasar los valores positivos y convierte los negativos en 0.

- Cada neurona aporta un quiebre. La red combina muchas y forma una curva con quiebres donde los datos lo piden: no hace falta decirle dónde está el quiebre ni qué ventana usar, y puede aplanarse con el frío más intenso.
- **Entradas:** la temperatura del pavimento y sus medias de 6, 12, 24, 48, 72 y 168 h, sin las partes bajo cero.
- Las entradas y la frecuencia se estandarizan (se les resta la media y se dividen por la desviación estándar de los folds de ajuste), para que todas tengan la misma escala.
- **Hiperparámetros:**
  - Neuronas por capa oculta: una capa de 10 o de 30, dos capas de 30, de 50 o de 100, o tres capas de 30 o de 50.
  - `alpha`: penalización de los pesos grandes, que evita que la red se aprenda el ruido (0.0001, 0.01, 0.1 o 1).
- **Parada temprana:** la red se ajusta por iteraciones. Se separa un 10 % de los folds de ajuste y se para cuando el error en ese 10 % deja de bajar.
- Los pesos empiezan al azar, así que se fija la semilla (42).

Cada combinación se evalúa con la misma validación cruzada por semanas. Tarda varios minutos, así que el resultado se guarda en un archivo y se lee de ahí las siguientes veces.
""")

code(r'''
# 1. Week-blocked cross-validation (step 3) of a neural network
def cross_validate_mlp(features, mode, hidden_layers, alpha):
    column = f"f{mode}"
    predictions = np.zeros(len(training))
    for fold in range(1, N_FOLDS + 1):
        is_validation = (training["fold"] == fold).to_numpy()
        fit_part = training[~is_validation]
        validation_part = training[is_validation]

        # Inputs and frequency scaled with the mean and standard deviation of the fit folds
        scaler = StandardScaler()
        x_fit = scaler.fit_transform(fit_part[features])
        x_validation = scaler.transform(validation_part[features])
        f_mean = fit_part[column].mean()
        f_std = fit_part[column].std()
        y_fit = (fit_part[column] - f_mean) / f_std

        model = MLPRegressor(hidden_layer_sizes=hidden_layers, alpha=alpha, early_stopping=True,
                             max_iter=2000, random_state=SEED)
        model.fit(x_fit, y_fit)
        predictions[is_validation] = model.predict(x_validation) * f_std + f_mean
    return predictions


# 2. Inputs of the flexible models: the pavement temperature and its means (no below-zero parts)
FLEXIBLE_FEATURES = ["T"]
for w in WINDOWS:
    FLEXIBLE_FEATURES.append(f"T_mean_{w}h")

# 3. Hyperparameter combinations
HIDDEN_LAYERS = {"10": (10,), "30": (30,), "30 y 30": (30, 30), "50 y 50": (50, 50), "100 y 100": (100, 100),
                 "30, 30 y 30": (30, 30, 30), "50, 50 y 50": (50, 50, 50)}
ALPHAS = [0.0001, 0.01, 0.1, 1]

# 4. Validation RMSE of every combination (saved in a file the first time)
MLP_FILE = "step_by_step_cache/mlp_cross_validation.csv"
if os.path.exists(MLP_FILE):
    mlp_table = pd.read_csv(MLP_FILE, dtype={"Neuronas por capa oculta": str})
else:
    rows = []
    for layers_label in HIDDEN_LAYERS:
        for alpha in ALPHAS:
            row = {"Neuronas por capa oculta": layers_label, "alpha": alpha}
            for mode in MODES:
                predictions = cross_validate_mlp(FLEXIBLE_FEATURES, mode, HIDDEN_LAYERS[layers_label], alpha)
                row[f"RMSE f{mode} (Hz)"] = rmse(training[f"f{mode}"] - predictions)
            rows.append(row)
    mlp_table = pd.DataFrame(rows)
    os.makedirs("step_by_step_cache", exist_ok=True)
    mlp_table.to_csv(MLP_FILE, index=False)

show_table(mlp_table, 11, "RMSE total (Ec. 2) de la validación cruzada por semanas de la red neuronal con cada "
           "combinación de hiperparámetros, temperatura del pavimento.", decimals=4)
''')

code(r'''
# Out-of-fold residuals of the best network of each mode (Table 12)
best_mlp = {}
for mode in MODES:
    column = f"RMSE f{mode} (Hz)"
    best_mlp[mode] = mlp_table.loc[mlp_table[column].idxmin()]
    hidden_layers = HIDDEN_LAYERS[best_mlp[mode]["Neuronas por capa oculta"]]
    predictions = cross_validate_mlp(FLEXIBLE_FEATURES, mode, hidden_layers, best_mlp[mode]["alpha"])
    training[f"res_mlp_f{mode}"] = training[f"f{mode}"] - predictions

    linear_rmse = rmse(training[f"res_linear_history_f{mode}"])
    mlp_rmse = rmse(training[f"res_mlp_f{mode}"])
    cold_residual = training.loc[coldest, f"res_mlp_f{mode}"].mean()
    print(f"f{mode}: best network {best_mlp[mode]['Neuronas por capa oculta']}, alpha {best_mlp[mode]['alpha']:g}; "
          f"RMSE {mlp_rmse:.4f} Hz (best linear {linear_rmse:.4f} Hz); "
          f"below 0 °C {rmse(training.loc[below_zero, f'res_mlp_f{mode}']):.4f} Hz "
          f"(linear {rmse(training.loc[below_zero, f'res_linear_history_f{mode}']):.4f} Hz); "
          f"mean residual below -3 °C {cold_residual:+.3f} Hz")

fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T"], training[f"res_mlp_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 10, "Residuos fuera del fold (Ec. 1) de la mejor red neuronal de cada modo (Tabla 11) frente a la "
            "temperatura del pavimento: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua marca 0 °C y la "
            "punteada −3 °C.")
''')

md(r"""
**Qué se ve:**

- **La red es mejor en $f_1$ y $f_3$** que la mejor regresión lineal (Tabla 11):
  - $f_1$: 0.0274 frente a 0.0367 Hz (−25 %); bajo 0 °C, 0.0496 frente a 0.0740 Hz.
  - $f_3$: 0.1025 frente a 0.1142 Hz (−10 %); bajo 0 °C, 0.1468 frente a 0.1794 Hz.
- **En $f_2$ sigue ganando la regresión lineal:** 0.0622 frente a 0.0657 Hz. La forma que se le dio (un quiebre en 0 °C en cada media) le sirve bien a $f_2$.
- **El frío intenso mejora:** el residuo medio bajo −3 °C pasa de −0.102 a −0.031 Hz en $f_1$ y de −0.212 a −0.101 Hz en $f_3$ (Figura 10). La curvatura de $f_1$ con el calor desaparece.
- **Hiperparámetros:** `alpha` = 1 empeora en todos los casos; con los demás valores casi no cambia. Las redes de dos o tres capas son mejores que las de una. Entre las redes grandes las diferencias son pequeñas (menos de 0.003 Hz).
- **Lo que queda:** cerca de 0 °C sigue la dispersión, sobre todo en $f_2$ y $f_3$ (Figura 10b y 10c).
""")

# ---------------------------------------------------------------- 8
md(r"""
---
<a id="sec8"></a>
## 8. Random forest

La red forma curvas con transiciones suaves entre sus quiebres. El congelamiento puede producir cambios bruscos de rigidez, así que se prueba un modelo de otra naturaleza, que divide las variables por rangos.

Un **árbol de regresión** divide las mediciones de entrenamiento con preguntas sobre una variable (por ejemplo, "¿$\bar{T}_{72}$ < −0.5 °C?") hasta llegar a grupos pequeños, las **hojas**, y predice la media de la frecuencia de la hoja. Un **random forest** promedia $B$ árboles:

$$
\hat{f}_m = \frac{1}{B} \sum_{b=1}^{B} h_b(\mathbf{x})
\tag{8}
$$

donde $h_b(\mathbf{x})$ es la predicción del árbol $b$ para las variables de entrada $\mathbf{x}$.

- Cada árbol se ajusta con una muestra al azar de las mediciones y, en cada división, elige entre unas pocas variables al azar. Así los árboles son distintos y su promedio tiene menos error que uno solo.
- **Entradas:** las mismas de la red (paso 7). No hace falta estandarizarlas: cada pregunta compara una sola variable con un valor.
- $B$ = 200 árboles y semilla 42.
- **Hiperparámetros:**
  - Mínimo de mediciones por hoja (1, 5, 10, 20 o 50): con hojas más grandes, los árboles son más cortos y se aprenden menos el ruido.
  - Variables por división (1, 3, 5 o 7): cuántas variables al azar compiten en cada pregunta.
- **Limitación:** fuera del rango del entrenamiento predice un valor constante. Las temperaturas de prueba quedan dentro del rango (paso 3.1).
""")

code(r'''
# 1. Week-blocked cross-validation (step 3) of a random forest
def cross_validate_forest(features, mode, min_samples_leaf, max_features):
    column = f"f{mode}"
    predictions = np.zeros(len(training))
    for fold in range(1, N_FOLDS + 1):
        is_validation = (training["fold"] == fold).to_numpy()
        fit_part = training[~is_validation]
        validation_part = training[is_validation]

        model = RandomForestRegressor(n_estimators=200, min_samples_leaf=min_samples_leaf,
                                      max_features=max_features, random_state=SEED, n_jobs=-1)
        model.fit(fit_part[features], fit_part[column])
        predictions[is_validation] = model.predict(validation_part[features])
    return predictions


# 2. Hyperparameter combinations
MIN_SAMPLES_LEAF = [1, 5, 10, 20, 50]
MAX_FEATURES = [1, 3, 5, 7]

# 3. Validation RMSE of every combination (saved in a file the first time)
FOREST_FILE = "step_by_step_cache/forest_cross_validation.csv"
if os.path.exists(FOREST_FILE):
    forest_table = pd.read_csv(FOREST_FILE)
else:
    rows = []
    for min_samples_leaf in MIN_SAMPLES_LEAF:
        for max_features in MAX_FEATURES:
            row = {"Mínimo por hoja": min_samples_leaf, "Variables por división": max_features}
            for mode in MODES:
                predictions = cross_validate_forest(FLEXIBLE_FEATURES, mode, min_samples_leaf, max_features)
                row[f"RMSE f{mode} (Hz)"] = rmse(training[f"f{mode}"] - predictions)
            rows.append(row)
    forest_table = pd.DataFrame(rows)
    os.makedirs("step_by_step_cache", exist_ok=True)
    forest_table.to_csv(FOREST_FILE, index=False)

show_table(forest_table, 12, "RMSE total (Ec. 2) de la validación cruzada por semanas del random forest con cada "
           "combinación de hiperparámetros, temperatura del pavimento.", decimals=4)
''')

code(r'''
# Out-of-fold residuals of the best forest of each mode (Table 13)
best_forest = {}
for mode in MODES:
    column = f"RMSE f{mode} (Hz)"
    best_forest[mode] = forest_table.loc[forest_table[column].idxmin()]
    predictions = cross_validate_forest(FLEXIBLE_FEATURES, mode, int(best_forest[mode]["Mínimo por hoja"]),
                                        int(best_forest[mode]["Variables por división"]))
    training[f"res_forest_f{mode}"] = training[f"f{mode}"] - predictions

    forest_rmse = rmse(training[f"res_forest_f{mode}"])
    cold_residual = training.loc[coldest, f"res_forest_f{mode}"].mean()
    print(f"f{mode}: best forest leaf {int(best_forest[mode]['Mínimo por hoja'])}, "
          f"features {int(best_forest[mode]['Variables por división'])}; RMSE {forest_rmse:.4f} Hz "
          f"(best network {rmse(training[f'res_mlp_f{mode}']):.4f} Hz); "
          f"below 0 °C {rmse(training.loc[below_zero, f'res_forest_f{mode}']):.4f} Hz; "
          f"mean residual below -3 °C {cold_residual:+.3f} Hz")

fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T"], training[f"res_forest_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 11, "Residuos fuera del fold (Ec. 1) del mejor random forest de cada modo (Tabla 12) frente a la "
            "temperatura del pavimento: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua marca 0 °C y la "
            "punteada −3 °C.")
''')

md(r"""
**Qué se ve:**

- **El random forest queda parecido a la red** (Tabla 12): su mejor combinación da 0.0268 Hz en $f_1$ (red: 0.0274 Hz), 0.0658 Hz en $f_2$ (red: 0.0657 Hz) y 0.1002 Hz en $f_3$ (red: 0.1025 Hz).
- **Es el mejor en $f_3$ bajo 0 °C:** 0.1323 Hz, frente a 0.1468 Hz de la red.
- **En $f_2$ sigue ganando la regresión lineal** (0.0622 Hz).
- **Con el frío intenso se queda corto:** el residuo medio bajo −3 °C es positivo (+0.037 Hz en $f_1$, +0.092 Hz en $f_2$, +0.086 Hz en $f_3$; Figura 11). Cada hoja predice una media de mediciones, así que no llega a los valores más altos de la frecuencia.
- **Hiperparámetros:** con una variable por división es el peor en todos los modos; con 5 o 7 es el mejor. Con 7, todas las variables compiten en cada pregunta, así que los árboles solo se diferencian por la muestra de mediciones. Con hojas de 50 mediciones empeora; con 5 a 20 da casi lo mismo.

Los tres tipos de modelo quedan cerca entre sí en $f_1$ y $f_3$, con diferencias de milésimas de Hz. Hace falta un criterio para elegir.
""")

# ---------------------------------------------------------------- 9
md(r"""
---
<a id="sec9"></a>
## 9. Elección del modelo de cada modo

### 9.1 Criterio: regla de un error estándar

El RMSE de un modelo cambia de un fold a otro, así que el modelo con el menor RMSE puede ganar solo por azar, según cómo cayeron los folds. La **regla de un error estándar** elige el modelo más simple cuyo RMSE no se distingue del mejor:

$$
\text{RMSE}_j \le \text{RMSE}_{\min} + \frac{s_{\min}}{\sqrt{k}}
\tag{9}
$$

donde $\text{RMSE}_j$ es el RMSE del modelo $j$, $\text{RMSE}_{\min}$ el menor RMSE de todos los modelos, $s_{\min}$ la desviación estándar del RMSE de ese mejor modelo entre los folds y $k = 5$ el número de folds. El lado derecho es el **umbral**; $s_{\min}/\sqrt{k}$ es el error estándar.

- **Candidatos de cada modo:** las 8 opciones de la regresión lineal (Tabla 9, pavimento), las 28 redes (Tabla 11) y los 20 random forest (Tabla 12).
- **Orden de simplicidad:** primero el tipo de modelo, en el orden en que se probaron (regresión lineal, red neuronal, random forest). Dentro de la regresión y de la red, el de menos parámetros (en la regresión, uno por variable más $\beta_0$; en la red, sus pesos y sesgos, Ec. 7). Dentro del random forest, el de hojas más grandes.
- Entre los candidatos bajo el umbral se toma el primero en ese orden; si hay empate, el de menor RMSE.
""")

code(r'''
# 1. Number of parameters of a network: weights and biases of every layer (Eq. 7)
def count_mlp_parameters(n_inputs, hidden_layers):
    sizes = [n_inputs] + list(hidden_layers) + [1]    # inputs, hidden layers, output
    total = 0
    for i in range(len(sizes) - 1):
        total = total + sizes[i] * sizes[i + 1] + sizes[i + 1]
    return total


# 2. All the candidates. "Orden" is the model type and "Tamaño" orders the models of the same type
candidates = []
# 2a. Linear options (Table 10, pavement)
for option_label, windows in OPTIONS:
    table_row = linear_table[(linear_table["Temperatura"] == "Pavimento") & (linear_table["Variables"] == option_label)]
    n_parameters = len(linear_features("T", windows)) + 1
    candidate = {"Modelo": "Lineal, " + option_label, "Tipo": "Regresión lineal", "Orden": 1,
                 "Tamaño": n_parameters, "windows": windows, "Neuronas": "", "alpha": 0, "Hoja": 0, "Variables": 0}
    for mode in MODES:
        candidate[f"RMSE f{mode} (Hz)"] = table_row[f"RMSE f{mode} (Hz)"].iloc[0]
    candidates.append(candidate)
# 2b. Networks (Table 12)
for _, table_row in mlp_table.iterrows():
    layers_label = table_row["Neuronas por capa oculta"]
    n_parameters = count_mlp_parameters(len(FLEXIBLE_FEATURES), HIDDEN_LAYERS[layers_label])
    candidate = {"Modelo": f"Red {layers_label}, alpha = {table_row['alpha']:g}", "Tipo": "Red neuronal",
                 "Orden": 2, "Tamaño": n_parameters, "windows": [], "Neuronas": layers_label,
                 "alpha": table_row["alpha"], "Hoja": 0, "Variables": 0}
    for mode in MODES:
        candidate[f"RMSE f{mode} (Hz)"] = table_row[f"RMSE f{mode} (Hz)"]
    candidates.append(candidate)
# 2c. Random forests (Table 13): larger leaves = shorter trees = simpler
for _, table_row in forest_table.iterrows():
    leaf = int(table_row["Mínimo por hoja"])
    n_features = int(table_row["Variables por división"])
    candidate = {"Modelo": f"Random forest, hoja {leaf}, {n_features} variables", "Tipo": "Random forest",
                 "Orden": 3, "Tamaño": -leaf, "windows": [], "Neuronas": "", "alpha": 0, "Hoja": leaf,
                 "Variables": n_features}
    for mode in MODES:
        candidate[f"RMSE f{mode} (Hz)"] = table_row[f"RMSE f{mode} (Hz)"]
    candidates.append(candidate)
candidates = pd.DataFrame(candidates)


# 3. Out-of-fold predictions of one candidate
def predict_candidate(candidate, mode):
    if candidate["Tipo"] == "Regresión lineal":
        return cross_validate("Lineal", linear_features("T", candidate["windows"]), mode)
    elif candidate["Tipo"] == "Red neuronal":
        return cross_validate_mlp(FLEXIBLE_FEATURES, mode, HIDDEN_LAYERS[candidate["Neuronas"]], candidate["alpha"])
    else:
        return cross_validate_forest(FLEXIBLE_FEATURES, mode, int(candidate["Hoja"]), int(candidate["Variables"]))


# 4. One-standard-error rule (Eq. 9) in each mode
chosen_models = {}
thresholds = {}
rows = []
for mode in MODES:
    column = f"RMSE f{mode} (Hz)"

    # 4a. Best candidate and the standard deviation of its RMSE between folds
    best = candidates.loc[candidates[column].idxmin()]
    residuals = training[f"f{mode}"] - predict_candidate(best, mode)
    fold_errors = []
    for fold in range(1, N_FOLDS + 1):
        fold_errors.append(rmse(residuals[training["fold"] == fold]))
    s_min = np.std(fold_errors, ddof=1)
    threshold = best[column] + s_min / np.sqrt(N_FOLDS)

    # 4b. Simplest candidate under the threshold (model type, then size, then RMSE)
    under_threshold = candidates[candidates[column] <= threshold]
    under_threshold = under_threshold.sort_values(["Orden", "Tamaño", column])
    chosen = under_threshold.iloc[0]
    chosen_models[mode] = chosen
    thresholds[mode] = threshold

    rows.append({
        "Modo": mode,
        "Menor RMSE": best["Modelo"],
        "RMSE mín. (Hz)": best[column],
        "s mín. (Hz)": s_min,
        "Umbral (Hz)": threshold,
        "Candidatos bajo el umbral": len(under_threshold),
        "Elegido": chosen["Modelo"],
        "RMSE elegido (Hz)": chosen[column],
    })
show_table(pd.DataFrame(rows), 13, "Regla de un error estándar (Ec. 9) en cada modo: candidato con menor RMSE, "
           "desviación estándar de su RMSE entre folds, umbral, número de candidatos bajo el umbral y modelo "
           "elegido.", decimals=4)
''')

code(r'''
TYPE_STYLES = [("Regresión lineal", "o", "tab:blue"), ("Red neuronal", "s", "tab:orange"),
               ("Random forest", "^", "tab:green")]

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for i in range(3):
    mode = MODES[i]
    column = f"RMSE f{mode} (Hz)"
    ax = axes[i]
    # One position per candidate: its row number in the candidates table
    for type_label, marker, color in TYPE_STYLES:
        type_rows = candidates[candidates["Tipo"] == type_label]
        ax.plot(type_rows.index, type_rows[column], marker, color=color, label=type_label)
    chosen = chosen_models[mode]
    ax.plot(chosen.name, chosen[column], "*", markersize=16, color="tab:red", label="Elegido")
    ax.axhline(thresholds[mode], color="black", linestyle="--", label="Umbral (Ec. 9)")
    ax.set_xlabel("Candidato (en el orden de las Tablas 9, 11 y 12)")
    ax.set_ylabel(f"RMSE de $f_{mode}$ (Hz)")
    ax.set_title(labels[i], loc="left")
    ax.grid(alpha=0.3)
axes[0].legend(fontsize=8)

fig.tight_layout()
show_figure(fig, 12, "RMSE de validación (Ec. 2) de todos los candidatos con la temperatura del pavimento, umbral "
            "de la regla de un error estándar (Ec. 9) y modelo elegido (estrella roja): (a) $f_1$, (b) $f_2$, "
            "(c) $f_3$.")
''')

md(r"""
**Qué se ve** (Tabla 13, Figura 12):

- **$f_1$:** el menor RMSE es de un random forest (0.0268 Hz), pero cambia mucho entre folds ($s_{\min}$ = 0.0071 Hz) y el umbral queda en 0.0299 Hz. Bajo el umbral hay 26 candidatos, ninguno lineal. El más simple es la red de dos capas de 30 (`alpha` = 0.01, 0.0291 Hz).
- **$f_2$:** el menor RMSE es de la regresión lineal con todas las ventanas (0.0622 Hz). Bajo el umbral (0.0638 Hz) solo está también la regresión con la ventana de una semana (0.0628 Hz, 5 parámetros), y se elige esa. Ninguna red ni ningún random forest llega al umbral.
- **$f_3$:** el menor RMSE es de un random forest (0.1002 Hz) y el umbral queda en 0.1016 Hz. Bajo el umbral solo hay 4 random forest; ninguna red llega (la mejor, 0.1025 Hz). Se elige el de hojas más grandes (20 mediciones, 0.1015 Hz).

**Decisión:** el modelo de cada modo, con la temperatura del pavimento, es:

**Tabla 14.** Modelo elegido para cada modo.

| Modo | Modelo | Variables de entrada | Hiperparámetros | RMSE de validación (Hz) |
|---|---|---|---|---|
| $f_1$ | Red neuronal (Ec. 7) | $T$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$ | Dos capas de 30, `alpha` = 0.01 | 0.0291 |
| $f_2$ | Regresión lineal (Ec. 5) | $T$, $\min(T, 0)$, $\bar{T}_{168}$, $\min(\bar{T}_{168}, 0)$ | — | 0.0628 |
| $f_3$ | Random forest (Ec. 8) | $T$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$ | 200 árboles, mínimo 20 por hoja, 7 variables por división | 0.1015 |
""")

# ---------------------------------------------------------------- 10
md(r"""
---
<a id="sec10"></a>
## 10. Residuos en los bloques de prueba

Para el monitoreo, cada modelo de la Tabla 14 se ajusta con **todo el entrenamiento**, con los mismos hiperparámetros. Después predice la frecuencia de cada medición válida de los bloques de prueba (Tabla 3), y el residuo (Ec. 1) es la frecuencia medida menos la predicha.

- Las variables de entrada se calculan igual que en el entrenamiento: con la medición actual y las anteriores (Ec. 4).
- En el entrenamiento se usan los residuos fuera del fold del modelo elegido (paso 9). Así se comparan con residuos de mediciones que el modelo no vio, igual que en la prueba.
""")

code(r'''
# 1. Variables of the linear model (Eq. 5) for all the measurements
data["T_below_zero"] = np.minimum(data["T"], 0)
for w in WINDOWS:
    data[f"T_mean_{w}h_below_zero"] = np.minimum(data[f"T_mean_{w}h"], 0)

# 2. Measurements to predict: the valid ones of the test blocks
test = data[data["valid"] & (data["block"] != "Entrenamiento")].copy()

# 3. f1: neural network with two layers of 30 and alpha = 0.01 (Table 15)
scaler = StandardScaler()
x_training = scaler.fit_transform(training[FLEXIBLE_FEATURES])
f1_mean = training["f1"].mean()
f1_std = training["f1"].std()
network = MLPRegressor(hidden_layer_sizes=(30, 30), alpha=0.01, early_stopping=True, max_iter=2000,
                       random_state=SEED)
network.fit(x_training, (training["f1"] - f1_mean) / f1_std)
test["predicted_f1"] = network.predict(scaler.transform(test[FLEXIBLE_FEATURES])) * f1_std + f1_mean

# 4. f2: linear regression with the one-week window (Table 15)
F2_FEATURES = linear_features("T", [168])
linear_model = LinearRegression()
linear_model.fit(training[F2_FEATURES], training["f2"])
test["predicted_f2"] = linear_model.predict(test[F2_FEATURES])

# 5. f3: random forest with leaves of at least 20 and 7 variables per split (Table 15)
forest = RandomForestRegressor(n_estimators=200, min_samples_leaf=20, max_features=7, random_state=SEED, n_jobs=-1)
forest.fit(training[FLEXIBLE_FEATURES], training["f3"])
test["predicted_f3"] = forest.predict(test[FLEXIBLE_FEATURES])

# 6. Residuals (Eq. 1): test blocks with the final models, training out of the fold (step 9)
for mode in MODES:
    test[f"residual_f{mode}"] = test[f"f{mode}"] - test[f"predicted_f{mode}"]
    training[f"residual_f{mode}"] = training[f"f{mode}"] - predict_candidate(chosen_models[mode], mode)

# 7. One table with the residuals of all the blocks, in time order
columns = ["start", "block", "T", "residual_f1", "residual_f2", "residual_f3"]
residuals_all = pd.concat([training[columns], test[columns]]).sort_values("start")

# 8. Mean and standard deviation of the residual of each mode in each block
rows = []
for block in BLOCK_USE:
    block_rows = residuals_all[residuals_all["block"] == block]
    if len(block_rows) == 0:
        continue                                  # the preparation has no valid measurements
    row = {"Bloque": block, "Mediciones": len(block_rows)}
    for mode in MODES:
        row[f"Media f{mode} (Hz)"] = block_rows[f"residual_f{mode}"].mean()
        row[f"Desv. est. f{mode} (Hz)"] = block_rows[f"residual_f{mode}"].std()
    rows.append(row)
show_table(pd.DataFrame(rows), 15, "Media y desviación estándar del residuo (Ec. 1) de cada modo en cada bloque. "
           "Entrenamiento: residuos fuera del fold; bloques de prueba: modelos ajustados con todo el entrenamiento.",
           decimals=4)
''')

code(r'''
# Residuals in time: (1) whole monitoring, (2) from the summer test on
PERIODS = [(data["start"].min(), data["start"].max(), 13),
           (pd.Timestamp("1998-07-01"), data["start"].max(), 14)]

for period_start, period_end, figure_number in PERIODS:
    in_period = (residuals_all["start"] >= period_start) & (residuals_all["start"] <= period_end)
    period_rows = residuals_all[in_period]

    fig, axes = plt.subplots(3, 1, figsize=(13, 8), sharex=True)
    for i in range(3):
        mode = MODES[i]
        for block in BLOCK_USE:
            block_rows = period_rows[period_rows["block"] == block]
            if len(block_rows) > 0:
                axes[i].plot(block_rows["start"], block_rows[f"residual_f{mode}"], ".", markersize=2,
                             color=COLORS[block], label=block)
        axes[i].axhline(0, color="black", linewidth=1)
        axes[i].axvline(DAMAGE_START, color="tab:red", linestyle="--")
        axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
        axes[i].set_title(labels[i], loc="left")
        axes[i].grid(alpha=0.3)
    axes[0].legend(markerscale=6, fontsize=8, loc="upper left")

    fig.tight_layout()
    show_figure(fig, figure_number, f"Residuos (Ec. 1) de los modelos elegidos (Tabla 14) del "
                f"{period_start:%d.%m.%Y} al {period_end:%d.%m.%Y}, por bloque: (a) $f_1$, (b) $f_2$, (c) $f_3$. "
                "La línea discontinua roja marca el primer descenso de la pila (11.08.1998, 13:15).")
''')

md(r"""
**Qué se ve:**

- **Puente sano, invierno** (Tabla 15, Figura 13): los residuos se parecen a los del entrenamiento. Las medias están cerca de 0 (de 0.007 a 0.023 Hz) y las desviaciones estándar son iguales o menores, salvo en $f_3$ (0.107 frente a 0.102 Hz).
- **Puente sano, verano** (Figura 14):
  - La dispersión es igual o menor que en el entrenamiento.
  - En $f_2$, los residuos quedan desplazados hacia abajo: media de −0.063 Hz, una desviación estándar del entrenamiento. Ya bajaban en los últimos días del entrenamiento (Figura 14b). Con estos datos no se identifica la causa.
  - El 15 y 16.07 hay unas pocas mediciones con residuos muy negativos en $f_1$ (hasta −0.33 Hz) y en $f_3$ (hasta −0.47 Hz), solo en algunas horas seguidas.
- **Puente con daño** (Figura 14):
  - **$f_2$ es el modo más sensible.** Su residuo baja de golpe a unos −0.25 Hz desde el primer descenso de la pila y después a −0.35 y −0.5 Hz, por escalones. En promedio, −0.410 Hz, unas 6.5 veces su desviación estándar del entrenamiento (0.063 Hz).
  - $f_3$ baja a entre −0.1 y −0.2 Hz, y $f_1$ baja poco a poco hasta unos −0.1 Hz. En promedio, los dos bajan unas 2 veces su desviación estándar del entrenamiento.
- **Ruido:**
  - Hay puntos aislados en todos los bloques, como los de la Figura 1.
  - En el entrenamiento hay episodios de varios días con residuos del mismo signo (por ejemplo, a principios de diciembre y en febrero), y aparecen en los tres modos a la vez.

**Decisión:** los modelos de la Tabla 14 se mantienen. Con el puente sano, los residuos de prueba tienen una dispersión parecida a la del entrenamiento, y con el daño se salen, sobre todo en $f_2$. Falta convertir los tres residuos de cada medición en una alarma.
""")

# ---------------------------------------------------------------- 11
md(r"""
---
<a id="sec11"></a>
## 11. Un indicador con los tres residuos

En un puente real no se sabe de antemano qué modo va a cambiar con el daño: depende de dónde y cómo ocurra. Por eso se usan los **tres residuos**, no uno solo.

Para juntarlos hay que saber cómo son con el puente sano: su escala y si se mueven juntos. Se mira en los residuos fuera del fold del entrenamiento.
""")

code(r'''
# 1. Training residuals (out of the fold, step 10) of the three modes
RESIDUAL_COLUMNS = ["residual_f1", "residual_f2", "residual_f3"]
training_residuals = training[RESIDUAL_COLUMNS]

# 2. Standard deviation of each mode and correlation between modes
correlation = training_residuals.corr()
rows = []
for mode in MODES:
    column = f"residual_f{mode}"
    row = {"Modo": mode, "Desv. est. (Hz)": training_residuals[column].std()}
    for other_mode in MODES:
        row[f"Correlación con f{other_mode}"] = correlation.loc[column, f"residual_f{other_mode}"]
    rows.append(row)
show_table(pd.DataFrame(rows), 16, "Desviación estándar del residuo (Ec. 1) de cada modo y correlación entre los "
           "residuos de los tres modos, en el entrenamiento (fuera del fold).", decimals=3)
''')

code(r'''
# Histograms of the training residuals, with the normal curve of the same mean and standard deviation
#    Row 1: linear vertical axis (shape of the distribution). Row 2: logarithmic vertical axis (tails).
fig, axes = plt.subplots(2, 3, figsize=(14, 7))
for i in range(3):
    mode = MODES[i]
    values = training_residuals[f"residual_f{mode}"]
    mean = values.mean()
    std = values.std()
    x = np.linspace(values.min(), values.max(), 300)
    normal = np.exp(-0.5 * ((x - mean) / std) ** 2) / (std * np.sqrt(2 * np.pi))

    for row in range(2):
        ax = axes[row][i]
        ax.hist(values, bins=80, density=True, alpha=0.6, label="Residuos del entrenamiento")
        ax.plot(x, normal, color="black", label="Normal con la misma media y desviación")
        ax.set_xlabel(f"Residuo de $f_{mode}$ (Hz)")
        ax.grid(alpha=0.3)
    axes[0][i].set_ylabel("Densidad")
    axes[1][i].set_ylabel("Densidad (escala logarítmica)")
    axes[1][i].set_yscale("log")
    axes[1][i].set_ylim(bottom=0.01)
    axes[0][i].set_title(labels[i], loc="left")
    axes[1][i].set_title(labels[3 + i], loc="left")

    # Share of residuals farther than 3 standard deviations from the mean (normal: 0.27 %)
    beyond = (np.abs(values - mean) > 3 * std).mean() * 100
    print(f"f{mode}: {beyond:.2f} % of the residuals beyond 3 standard deviations (normal: 0.27 %)")
axes[0][0].legend(fontsize=8)

fig.tight_layout()
show_figure(fig, 15, "Histograma de los residuos fuera del fold (Ec. 1) del entrenamiento, con la curva normal de "
            "la misma media y desviación estándar: arriba con eje vertical lineal ((a) $f_1$, (b) $f_2$, "
            "(c) $f_3$) y abajo con eje vertical logarítmico, para ver las colas ((d) $f_1$, (e) $f_2$, (f) $f_3$).")
''')


md(r"""
- **Los residuos no son normales** (Figura 15). Con el eje lineal (15a–c), el centro es más alto y estrecho que la curva normal: la mayoría de los residuos están más cerca de 0 de lo que esperaría una normal. Con el eje logarítmico (15d–f) se ven las colas: son más pesadas que las de la normal, sobre todo la negativa. Entre el 1.2 y el 1.8 % de los residuos están a más de 3 desviaciones estándar de la media; en una normal serían el 0.27 %. Son los puntos aislados del paso 10.
""")

md(r"""
- **Escalas distintas:** la desviación estándar de $f_3$ es unas 3.5 veces la de $f_1$ (Tabla 16). Si se sumaran los residuos tal cual, $f_3$ dominaría el indicador.
- **Se mueven algo juntos:** la correlación entre modos es positiva, de 0.19 a 0.26 (Tabla 16). Es baja, pero no nula: los episodios de varios días del paso 10 aparecen en los tres modos. Si se trataran como independientes, esos episodios pesarían de más.

La **distancia de Mahalanobis** resuelve las dos cosas. Mide qué tan lejos está el vector de residuos de una medición del comportamiento del puente sano, en unidades de su variación y descontando lo que los modos tienen en común:

$$
D_i^2 = \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)^\top \mathbf{S}^{-1} \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)
\tag{10}
$$

donde $\mathbf{r}_i = (r_{1,i}, r_{2,i}, r_{3,i})$ es el vector con los residuos de los tres modos en la medición $i$ (Ec. 1), $\bar{\mathbf{r}}$ su media en el entrenamiento y $\mathbf{S}$ su matriz de covarianza en el entrenamiento.

- Si los residuos no estuvieran correlacionados, $D_i^2$ sería la suma de los tres residuos al cuadrado, cada uno dividido por su varianza.
- $\bar{\mathbf{r}}$ y $\mathbf{S}$ se calculan solo con el entrenamiento. Si los residuos fueran normales, $D^2$ del puente sano tendría media 3 (uno por modo).
- Cualquier cambio grande en uno o en varios modos aumenta $D^2$.
""")

code(r'''
# 1. Mean vector and covariance matrix of the training residuals (Eq. 10)
residual_mean = training_residuals.mean().to_numpy()
covariance = np.cov(training_residuals.to_numpy(), rowvar=False)
inverse_covariance = np.linalg.inv(covariance)


# 2. Squared Mahalanobis distance of every measurement (Eq. 10)
def mahalanobis_squared(residual_table):
    distances = []
    for _, row in residual_table.iterrows():
        difference = row[RESIDUAL_COLUMNS].to_numpy(dtype=float) - residual_mean
        distances.append(difference @ inverse_covariance @ difference)    # @ is the matrix product
    return distances


residuals_all["D2"] = mahalanobis_squared(residuals_all)

# 3. Summary of D2 in each block
rows = []
for block in BLOCK_USE:
    block_rows = residuals_all[residuals_all["block"] == block]
    if len(block_rows) == 0:
        continue                                  # the preparation has no valid measurements
    rows.append({
        "Bloque": block,
        "Mediciones": len(block_rows),
        "Media de D²": block_rows["D2"].mean(),
        "Mediana de D²": block_rows["D2"].median(),
        "D² máximo": block_rows["D2"].max(),
    })
show_table(pd.DataFrame(rows), 17, "Distancia de Mahalanobis al cuadrado (Ec. 10) en cada bloque.", decimals=2)
''')

code(r'''
fig, axes = plt.subplots(2, 1, figsize=(13, 7))
PANELS = [(data["start"].min(), "(a)"), (pd.Timestamp("1998-07-01"), "(b)")]
for i in range(2):
    period_start, panel_label = PANELS[i]
    period_rows = residuals_all[residuals_all["start"] >= period_start]
    for block in BLOCK_USE:
        block_rows = period_rows[period_rows["block"] == block]
        if len(block_rows) > 0:
            axes[i].plot(block_rows["start"], block_rows["D2"], ".", markersize=2, color=COLORS[block], label=block)
    axes[i].axvline(DAMAGE_START, color="tab:red", linestyle="--")
    axes[i].set_yscale("log")
    axes[i].set_ylabel("$D^2$")
    axes[i].set_title(panel_label, loc="left")
    axes[i].grid(alpha=0.3)
axes[0].legend(markerscale=6, fontsize=8, loc="upper left")

fig.tight_layout()
show_figure(fig, 16, "Distancia de Mahalanobis al cuadrado (Ec. 10, escala logarítmica) por bloque: (a) todo el "
            "monitoreo y (b) desde el 01.07.1998. La línea discontinua roja marca el primer descenso de la pila.")
''')

md(r"""
**Qué se ve:**

- **Entrenamiento** (Tabla 17): la media de $D^2$ es 3.00, pero la mediana es 1.24. Casi todas las mediciones tienen $D^2$ pequeño y unas pocas muy grande (hasta 118). Además hay episodios de varios días con $D^2$ entre 10 y 30, como a principios de febrero (Figura 16a).
- **Puente sano, invierno:** igual que el entrenamiento (mediana 1.16, máximo 35.6).
- **Puente sano, verano:**
  - La mediana es mayor (1.93), por el desplazamiento de $f_2$ del paso 10.
  - Las horas del 15 y 16.07 llegan a $D^2$ = 136, más que el máximo del entrenamiento (Figura 16b).
- **Puente con daño:** la mediana es 49, unas 40 veces la del entrenamiento, y $D^2$ sube por escalones. Pero en los primeros días después del descenso de la pila, $D^2$ está entre 10 y 30 (Figura 16b), por debajo de las horas aisladas del puente sano.
- **Consecuencia:**
  - Un límite sobre cada hora tendría que estar por encima de 136 para no dar alarma el 15 y 16.07. Con ese límite, los primeros días del daño no darían alarma.
  - Hay una diferencia útil: las horas altas del puente sano son pocas y aisladas, mientras que el daño se mantiene en el tiempo.

**Decisión:** el indicador es la distancia de Mahalanobis al cuadrado, $D^2$ (Ec. 10). Falta tratar el ruido de las horas aisladas.
""")

# ---------------------------------------------------------------- 12
md(r"""
---
<a id="sec12"></a>
## 12. Suavizado en el tiempo y límite de alarma

### 12.1 Suavizado

En el paso 11, $D^2$ de una sola hora es muy ruidoso: una hora con un error de identificación lo hace saltar tanto como el daño. Pero el daño se mantiene en el tiempo y las horas malas no. Por eso la alarma no se basa en una hora, sino en un **promedio móvil exponencial** (EWMA, *exponentially weighted moving average*) de $D^2$:

$$
Z_i = \lambda \, D_i^2 + (1 - \lambda) \, Z_{i-1}
\tag{11}
$$

donde $D_i^2$ es la distancia de Mahalanobis de la medición $i$ (Ec. 10), $Z_{i-1}$ el indicador suavizado de la medición anterior, $Z_i$ el de la medición actual y $\lambda$ (entre 0 y 1) el peso de la medición actual.

- **Cálculo:** medición por medición, en orden de tiempo. En la primera, $Z_1 = D_1^2$. En cada una de las siguientes, se combina su $D^2$ con el $Z$ de la anterior.
- **Pesos:** al repetir la fórmula, la medición de hace $k$ horas pesa $\lambda (1 - \lambda)^k$. Con $\lambda = 0.1$: 0.10 la actual, 0.09 la anterior, 0.081 la de hace 2 horas y 0.035 la de hace 10 horas.
- **Qué controla $\lambda$:** con $\lambda$ grande, $Z$ sigue de cerca las últimas horas y reacciona rápido, pero tiene más ruido. Con $\lambda$ pequeño, promedia más horas: una hora mala casi no lo mueve, pero responde más lento. Con $\lambda = 1$, $Z = D^2$ (sin suavizar).
- $\lambda$ no se calcula; es un hiperparámetro que se elige (paso 12.3).
- Se aplica a todas las mediciones válidas en orden de tiempo, como en un monitoreo continuo. Después de un vacío sin mediciones, se sigue desde el último $Z$.

**Tabla 18.** Ejemplo ilustrativo del cálculo de $Z$ (Ec. 11) con $\lambda = 0.1$ (valores inventados, no del puente).

| Hora | $D^2$ | Cálculo | $Z$ |
|---|---|---|---|
| 1 | 1.0 | primera medición | 1.00 |
| 2 | 1.5 | 0.1 × 1.5 + 0.9 × 1.00 | 1.05 |
| 3 | 136 (hora mala) | 0.1 × 136 + 0.9 × 1.05 | 14.5 |
| 4 | 1.2 | 0.1 × 1.2 + 0.9 × 14.5 | 13.2 |
| 5 | 20 (empieza un cambio sostenido) | 0.1 × 20 + 0.9 × 13.2 | 13.9 |
| 6 | 20 | 0.1 × 20 + 0.9 × 13.9 | 14.5 |

La hora mala sube $Z$ de golpe, pero después $Z$ baja poco a poco. Un cambio sostenido lleva $Z$ hacia su nivel y lo mantiene ahí.
""")

code(r'''
# EWMA of D2 (Eq. 11), measurement by measurement in time order
def ewma(values, smoothing):
    smoothed = []
    previous = None
    for value in values:
        if previous is None:
            current = value                                          # first measurement
        else:
            current = smoothing * value + (1 - smoothing) * previous
        smoothed.append(current)
        previous = current
    return smoothed


LAMBDAS = [1, 0.3, 0.1, 0.05]
for smoothing in LAMBDAS:
    residuals_all[f"Z_{smoothing}"] = ewma(residuals_all["D2"], smoothing)
''')

md(r"""
### 12.2 Límite de alarma

El límite se fija solo con el puente sano, con los valores de $Z$ del entrenamiento (residuos fuera del fold, como si fueran mediciones nuevas):

1. Se toman los $n$ valores de $Z$ del entrenamiento y se ordenan de menor a mayor.
2. Se elige un percentil $p$. El límite $Z_\text{lím}$ es el valor que deja por debajo el $p$ % de ellos. Está en la posición

$$
k = \frac{p}{100} \, (n - 1)
\tag{12}
$$

de la lista ordenada, contando desde 0. Si $k$ no es entero, se interpola entre los dos valores vecinos. En el código es `np.percentile(Z, p)`.

3. Durante el monitoreo, cada medición con $Z > Z_\text{lím}$ es una **alarma**; las demás son **normales**.

- **Qué significa $p$:** con el puente sano, $Z$ supera el límite en el $(100 - p)$ % de las horas. Esas son falsas alarmas.
- Con $p$ más bajo, el límite baja: el daño se detecta antes, pero hay más falsas alarmas. Con $p$ más alto, al revés.
- **Por qué no un límite teórico:** si los residuos fueran normales, $D^2$ seguiría una distribución conocida (chi-cuadrado) y el límite saldría de una tabla. Pero los residuos tienen colas más pesadas que la normal (Figura 15), y la media de $D^2$ en el entrenamiento es 3.00 con mediana de solo 1.24 (Tabla 17). Un límite teórico daría más falsas alarmas de las previstas. El percentil del entrenamiento no supone ninguna distribución.

### 12.3 Elección de $\lambda$ y del percentil

El objetivo es detectar el daño temprano, aceptando algunas falsas alarmas siempre que no sean excesivas. Se comparan varias combinaciones solo con el entrenamiento (246 días), con dos medidas:

- **Episodios de falsa alarma:** alarmas separadas por menos de 24 h cuentan como un solo episodio, porque cada episodio sería una inspección.
- **Horas para detectar un cambio sostenido de referencia:** $D^2$ pasa de su nivel sano típico (la mediana del entrenamiento) al valor que el puente sano solo supera el 1 % de las horas (su percentil 99), y se queda ahí. Es un cambio inventado, que no usa los datos del daño.
""")

code(r'''
# 1. Number of alarm episodes: alarms less than 24 h apart are one episode
def count_episodes(alarm, starts):
    episodes = 0
    last_alarm = None
    for is_alarm, start in zip(alarm, starts):
        if is_alarm:
            if last_alarm is None or start - last_alarm > pd.Timedelta(hours=24):
                episodes = episodes + 1
            last_alarm = start
    return episodes


# 2. Reference sustained change: D2 jumps from its typical healthy level to its 99th percentile
training_rows = residuals_all[residuals_all["block"] == "Entrenamiento"]
healthy_level = training_rows["D2"].median()
reference_level = np.percentile(training_rows["D2"], 99)
print(f"Typical healthy D2 (median): {healthy_level:.2f}; reference level (99th percentile): {reference_level:.1f}")

# 3. Limit (Eq. 12), training episodes and detection hours of each combination
PERCENTILES = [90, 95, 97.5, 99]
rows = []
for smoothing in LAMBDAS:
    for percentile in PERCENTILES:
        z_training = training_rows[f"Z_{smoothing}"]
        limit = np.percentile(z_training, percentile)
        episodes = count_episodes(z_training > limit, training_rows["start"])

        # Hours until Z (Eq. 11) passes the limit after the reference change (at most 1000)
        z = healthy_level
        hours = 0
        while z <= limit and hours < 1000:
            z = smoothing * reference_level + (1 - smoothing) * z
            hours = hours + 1
        if hours == 1000:
            hours = np.nan                         # never passes the limit

        rows.append({"λ": f"{smoothing:g}", "Percentil, p": f"{percentile:g}", "Límite, Z_lím": limit,
                     "Episodios de falsa alarma (246 días)": episodes,
                     "Horas para detectar el cambio de referencia": hours})
show_table(pd.DataFrame(rows), 19, "Límite de alarma (Ec. 12), episodios de falsa alarma en el entrenamiento y horas "
           "para detectar el cambio sostenido de referencia, para cada combinación de λ (Ec. 11) y percentil.",
           decimals=1)
''')

md(r"""
**Qué se ve** (Tabla 19):

- **Sin suavizar** ($\lambda = 1$), hay entre 24 y 56 episodios de falsa alarma en 246 días: de 3 a 7 al mes.
- **Suavizar reduce mucho los episodios** y casi no retrasa la detección del cambio de referencia. Con $\lambda = 0.1$ y $p = 95$ hay 9 episodios (uno al mes) y el cambio se detecta en 3 horas.
- Con más suavizado ($\lambda = 0.05$) o un percentil más alto hay algo menos de episodios, pero la detección tarda más.

**Decisión:** $\lambda = 0.1$ y el límite en el **percentil 95** del entrenamiento. Del orden de un episodio de falsa alarma al mes se considera aceptable, y entre las combinaciones que lo cumplen es la que detecta más rápido el cambio de referencia.
""")

code(r'''
# Chosen smoothing and limit
LAMBDA = 0.1
PERCENTILE = 95
residuals_all["Z"] = residuals_all[f"Z_{LAMBDA}"]
training_rows = residuals_all[residuals_all["block"] == "Entrenamiento"]
Z_LIMIT = np.percentile(training_rows["Z"], PERCENTILE)
print(f"Limit: Z_lim = {Z_LIMIT:.2f} (percentile {PERCENTILE} of {len(training_rows)} training values)")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# (a) Histogram of Z in the training, linear axis (bins of equal width)
# (b) The same histogram with a logarithmic horizontal axis (bins of equal width in logarithmic scale)
linear_bins = np.linspace(0, training_rows["Z"].max(), 60)
log_bins = np.logspace(np.log10(training_rows["Z"].min()), np.log10(training_rows["Z"].max()), 60)
for i, bins in [(0, linear_bins), (1, log_bins)]:
    axes[i].hist(training_rows["Z"], bins=bins, color="tab:blue", alpha=0.7)
    axes[i].axvline(Z_LIMIT, color="tab:red", linestyle="--", label=f"Límite $Z_{{lím}}$ = {Z_LIMIT:.1f}")
    axes[i].set_ylabel("Mediciones")
    axes[i].text(Z_LIMIT * 1.1, axes[i].get_ylim()[1] * 0.8, f"{100 - PERCENTILE} %\nalarmas", color="tab:red")
    axes[i].text(Z_LIMIT * 0.9, axes[i].get_ylim()[1] * 0.8, f"{PERCENTILE} %\nnormales", ha="right")
    axes[i].legend(fontsize=8, loc="upper right")
axes[0].set_xlabel("$Z$ (Ec. 11)")
axes[1].set_xscale("log")
axes[1].set_xlabel("$Z$ (Ec. 11, escala logarítmica)")

# (c) Z in time, with the alarms in red
alarm = training_rows["Z"] > Z_LIMIT
axes[2].plot(training_rows.loc[~alarm, "start"], training_rows.loc[~alarm, "Z"], ".", markersize=2,
             color="tab:blue", label="Normal")
axes[2].plot(training_rows.loc[alarm, "start"], training_rows.loc[alarm, "Z"], ".", markersize=2,
             color="tab:red", label="Alarma")
axes[2].axhline(Z_LIMIT, color="tab:red", linestyle="--")
axes[2].set_yscale("log")
axes[2].set_ylabel("$Z$ (Ec. 11, escala logarítmica)")
axes[2].legend(markerscale=6, fontsize=8, loc="upper right")
axes[2].tick_params(axis="x", labelrotation=45)

for i in range(3):
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 17, "Indicador suavizado $Z$ (Ec. 11, λ = 0.1) del entrenamiento: histograma con eje horizontal "
            "(a) lineal y (b) logarítmico, con el límite en el percentil 95 (Ec. 12), y (c) en el tiempo, con las "
            "mediciones sobre el límite en rojo.")
''')

md(r"""
**Qué se ve** (Figura 17):

- **Histograma** (Figura 17a y 17b): casi todos los valores de $Z$ del puente sano están entre 1 y 5, y hay una cola larga hacia la derecha. El límite (8.5) deja a la derecha esa cola, el 5 % de las mediciones.
- **En el tiempo** (Figura 17c): las mediciones sobre el límite se agrupan en pocos episodios, no en horas sueltas. Todos son de invierno: el inicio del monitoreo (10.11, cuando $Z$ empieza con el $D^2$ de la primera medición), la helada de diciembre y la de principios de febrero. Desde marzo, $Z$ no pasa el límite.
""")

# ---------------------------------------------------------------- 13
md(r"""
---
<a id="sec13"></a>
## 13. Evaluación con los bloques de prueba

El sistema queda fijo con lo decidido en el entrenamiento: modelos de la Tabla 14, distancia de Mahalanobis (Ec. 10), suavizado con $\lambda = 0.1$ (Ec. 11) y límite en el percentil 95 del entrenamiento (Ec. 12). Ahora se evalúa **una sola vez** con los bloques de prueba, sin cambiar nada:

- **Puente sano (invierno y verano):** cuántas mediciones y cuántos episodios de falsa alarma da.
- **Puente con daño:** cuánto tarda la primera alarma desde el primer descenso de la pila (**retraso**) y qué parte de las mediciones con daño quedan en alarma.

### 13.1 Falsas alarmas y retraso
""")

code(r'''
# 1. Alarm: Z above the limit (step 12)
residuals_all["alarm"] = residuals_all["Z"] > Z_LIMIT

# 2. Healthy test blocks: measurements and episodes in alarm
rows = []
for block in ["Prueba, puente sano (invierno)", "Prueba, puente sano (verano)"]:
    block_rows = residuals_all[residuals_all["block"] == block]
    alarm_rows = block_rows[block_rows["alarm"]]
    alarm_days = sorted(set(alarm_rows["start"].dt.strftime("%d.%m")))
    rows.append({
        "Bloque": block,
        "Mediciones": len(block_rows),
        "En alarma": len(alarm_rows),
        "% en alarma": len(alarm_rows) / len(block_rows) * 100,
        "Episodios de falsa alarma": count_episodes(block_rows["alarm"], block_rows["start"]),
        "Días con alarma": ", ".join(alarm_days),
    })
show_table(pd.DataFrame(rows), 20, "Falsas alarmas en los bloques de prueba del puente sano. Un episodio agrupa "
           "alarmas separadas por menos de 24 h.", decimals=1)

# 3. Damage block: first alarm, delay and share of measurements in alarm
damage_rows = residuals_all[residuals_all["block"] == "Prueba, con daño"]
first_alarm = damage_rows[damage_rows["alarm"]]["start"].min()
delay_hours = (first_alarm - DAMAGE_START).total_seconds() / 3600
measurements_before = (damage_rows["start"] < first_alarm).sum()
after_first = damage_rows[damage_rows["start"] >= first_alarm]
damage_table = pd.DataFrame([{
    "Inicio del daño": f"{DAMAGE_START:%d.%m.%Y %H:%M}",
    "Primera alarma": f"{first_alarm:%d.%m.%Y %H:%M}",
    "Retraso (h)": delay_hours,
    "Mediciones antes de la alarma": measurements_before,
    "% en alarma (todo el bloque)": damage_rows["alarm"].mean() * 100,
    "% en alarma (desde la primera)": after_first["alarm"].mean() * 100,
}])
show_table(damage_table, 21, "Detección del daño: primera alarma, retraso desde el primer descenso de la pila y "
           "porcentaje de mediciones en alarma.", decimals=1)
''')

code(r'''
fig, axes = plt.subplots(2, 1, figsize=(13, 7))
PANELS = [(data["start"].min(), "(a)"), (pd.Timestamp("1998-07-01"), "(b)")]
for i in range(2):
    period_start, panel_label = PANELS[i]
    period_rows = residuals_all[residuals_all["start"] >= period_start]
    for block in BLOCK_USE:
        block_rows = period_rows[period_rows["block"] == block]
        if len(block_rows) > 0:
            axes[i].plot(block_rows["start"], block_rows["Z"], ".", markersize=2, color=COLORS[block], label=block)
    axes[i].axhline(Z_LIMIT, color="black", linestyle="--", label=f"Límite $Z_{{lím}}$ = {Z_LIMIT:.1f}")
    axes[i].axvline(DAMAGE_START, color="tab:red", linestyle=":")
    axes[i].set_yscale("log")
    axes[i].set_ylabel("$Z$ (Ec. 11, escala logarítmica)")
    axes[i].set_title(panel_label, loc="left")
    axes[i].grid(alpha=0.3)
axes[0].legend(markerscale=6, fontsize=8, loc="upper left")

fig.tight_layout()
show_figure(fig, 18, "Indicador suavizado $Z$ (Ec. 11) por bloque y límite de alarma (Ec. 12): (a) todo el monitoreo "
            "y (b) desde el 01.07.1998. La línea punteada roja marca el primer descenso de la pila.")
''')


md(r"""
**Qué se ve:**

- **Puente sano, invierno** (Tabla 20): 4 mediciones en alarma (1.2 %), en un solo episodio el 17.12.
- **Puente sano, verano:** 40 mediciones en alarma (12.3 %), en un solo episodio del 15 al 17.07. Es el error de identificación de unas 8 horas del 15.07 (paso 10): $Z$ sube hasta unos 45 y tarda unos dos días en volver bajo el límite (Figura 18b). El suavizado convierte esas 8 horas malas en un episodio más largo, pero sigue siendo uno solo.
- **Puente con daño** (Tabla 21):
  - La primera alarma llega el 12.08 a las 08:00, **18.8 h** después del primer descenso de la pila.
  - En ese tiempo solo hay 6 mediciones válidas: entre las 14:00 del 11.08 y las 02:00 del 12.08 no hay ninguna. La alarma llega en la séptima medición con daño.
  - Desde la primera alarma, el 100 % de las mediciones con daño quedan en alarma, y $Z$ sigue subiendo con cada descenso de la pila (Figura 18b).
""")
md(r"""
### 13.2 Separación entre puente sano y dañado (curva ROC)

El resultado anterior depende del límite elegido. Para ver qué tan bien separa el indicador al puente sano del dañado con **cualquier** límite, se usa la **curva ROC** (*receiver operating characteristic*):

- Para cada límite posible, se calcula la fracción de mediciones con daño en alarma (**tasa de detección**) y la fracción de mediciones sanas de prueba en alarma (**tasa de falsas alarmas**).
- La curva une esos puntos. Un indicador perfecto llega a detectar todo sin falsas alarmas (esquina superior izquierda); uno inútil sigue la diagonal.

El **área bajo la curva** (AUC, *area under the curve*) resume la curva en un número:

$$
\text{AUC} = P\left(Z_\text{daño} > Z_\text{sano}\right)
\tag{13}
$$

donde $Z_\text{daño}$ es el indicador de una medición con daño y $Z_\text{sano}$ el de una medición sana de prueba, tomadas al azar. Vale 1 si separa perfectamente y 0.5 si no separa nada.

Se calcula con las mediciones de los tres bloques de prueba (sanas: invierno y verano; dañadas: el bloque con daño), para $Z$ y, como comparación, para $D^2$ sin suavizar.
""")

code(r'''
# 1. Test measurements: 0 = healthy (winter and summer), 1 = damaged
test_rows = residuals_all[residuals_all["block"] != "Entrenamiento"]
is_damaged = (test_rows["block"] == "Prueba, con daño").astype(int)

# 2. ROC curve and AUC (Eq. 13) of each indicator
fig, ax = plt.subplots(figsize=(6, 5))
for column, indicator_label in [("Z", "$Z$ (suavizado, λ = 0.1)"), ("D2", "$D^2$ (sin suavizar)")]:
    false_alarm_rate, detection_rate, limits = roc_curve(is_damaged, test_rows[column])
    auc = roc_auc_score(is_damaged, test_rows[column])
    ax.plot(false_alarm_rate, detection_rate, label=f"{indicator_label}, AUC = {auc:.3f}")
    print(f"{column}: AUC = {auc:.3f}")

# 3. Point of the chosen limit
healthy_test = test_rows[is_damaged == 0]
damaged_test = test_rows[is_damaged == 1]
ax.plot((healthy_test["Z"] > Z_LIMIT).mean(), (damaged_test["Z"] > Z_LIMIT).mean(), "o", color="black",
        label=f"Límite elegido ($Z_{{lím}}$ = {Z_LIMIT:.1f})")
ax.plot([0, 1], [0, 1], color="gray", linestyle=":")
ax.set_xlabel("Tasa de falsas alarmas (mediciones sanas de prueba)")
ax.set_ylabel("Tasa de detección (mediciones con daño)")
ax.legend(fontsize=8, loc="lower right")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 19, "Curva ROC de los bloques de prueba con $Z$ (Ec. 11) y con $D^2$ (Ec. 10), su área bajo la "
            "curva (Ec. 13) y el punto del límite elegido.")
''')

md(r"""
**Qué se ve** (Figura 19):

- **El indicador separa casi perfectamente** al puente sano del dañado: AUC = 0.992 con $Z$ y 0.988 con $D^2$ sin suavizar.
- **El límite elegido** detecta el 98.8 % de las mediciones con daño, con el 6.8 % de las mediciones sanas de prueba en alarma (44 de 644, casi todas del episodio del 15 al 17.07).
- Las falsas alarmas que quedan vienen de un error de identificación de varias horas seguidas, no de la temperatura: los modelos de los pasos 6 a 9 sí siguen el efecto del frío y del calor.
""")

nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                  "language_info": {"name": "python"}}
nbf.write(nb, OUT)
print("written", len(cells), "cells")
