# Builds z24_step_by_step_short.ipynb (without outputs): shorter copy of z24_step_by_step.ipynb, ordered as a
# machine learning workflow. After running it, execute the notebook:
#   python build_step_by_step_short.py
#   jupyter nbconvert --to notebook --execute --inplace z24_step_by_step_short.ipynb
# Calculation cells are visible. Cells that only display a table or a figure carry the tag "hide-input",
# so the PDF export (export_pdf.py) shows their output but not their code.
import os

import nbformat as nbf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "z24_step_by_step_short.ipynb")

nb = nbf.v4.new_notebook()
cells = []


def md(s):
    cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))


# Calculation code: shown in the PDF
def code(s):
    cells.append(nbf.v4.new_code_cell(s.strip("\n")))


# Code that only displays a table or a figure: hidden in the PDF, its output is shown
def code_hidden(s):
    cell = nbf.v4.new_code_cell(s.strip("\n"))
    cell.metadata["tags"] = ["hide-input"]
    cells.append(cell)


md(r"""
# Z24: detección temprana de daño con machine learning

**Objetivo:** detectar el daño del puente lo antes posible a partir de sus frecuencias naturales, sin confundir con daño los cambios que produce la temperatura.

**Principio:** los modelos y el algoritmo de detección se construyen solo con el puente sano, como en un puente real. Los datos con daño se usan solo para evaluar, al final.

Cada sección dice qué se hace, qué se encontró y qué se decide para la siguiente.

**Índice**
1. [Datos](#sec1)
2. [Análisis exploratorio](#sec2)
3. [Limpieza de los datos](#sec3)
4. [Conjuntos de entrenamiento, validación y prueba](#sec4)
5. [Entrenamiento y evaluación de modelos](#sec5)
6. [Modelo seleccionado para cada frecuencia](#sec6)
7. [Algoritmo de detección de daño](#sec7)
8. [Evaluación con los conjuntos de prueba](#sec8)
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

# Dates on the figure axes in dd-mm-yyyy format
plt.rcParams["date.autoformatter.month"] = "%d-%m-%Y"
plt.rcParams["date.autoformatter.day"] = "%d-%m-%Y"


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
## 1. Datos

Los datos son las mediciones horarias del monitoreo continuo del puente Z24, del 10-11-1997 al 10-09-1998:

- **Frecuencias naturales** de los modos 1, 2 y 3 ($f_1$, $f_2$, $f_3$), obtenidas de las aceleraciones de cada medición con el método de descomposición en el dominio de la frecuencia (FDD). Son las variables que se predicen.
- **Temperatura del pavimento**, $T_\text{pav}$, y **de la losa**, $T_\text{losa}$. Son las variables de entrada candidatas.

El puente está sano hasta el 04-08-1998; desde el 11-08-1998 se le aplica daño.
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

# 3. Pavement temperature (T_pav) and slab temperature (T_slab)
temperatures["T_pav"] = temperatures[PAVEMENT_SENSORS].mean(axis=1)
temperatures["T_slab"] = temperatures[SLAB_SENSORS].mean(axis=1)

# 4. One table with both, in time order
data = pd.merge(frequencies, temperatures[["code", "T_pav", "T_slab"]], on="code", how="left")
data = data.sort_values("start").reset_index(drop=True)

# 5. Healthy bridge: measurements before the damage preparation
healthy = data[data["start"] < PREP_START]

correlation = healthy["T_pav"].corr(healthy["T_slab"])
print(f"All measurements: {len(data)}, from {data['start'].min():%d-%m-%Y} to {data['start'].max():%d-%m-%Y}")
print(f"Healthy measurements: {len(healthy)}, from {healthy['start'].min():%d-%m-%Y} to {healthy['start'].max():%d-%m-%Y}")
print(f"Correlation between pavement and slab temperature: {correlation:.3f}")
print(f"Pavement: from {healthy['T_pav'].min():.1f} to {healthy['T_pav'].max():.1f} °C")
print(f"Slab: from {healthy['T_slab'].min():.1f} to {healthy['T_slab'].max():.1f} °C")
''')

# ---------------------------------------------------------------- 2
md(r"""
---
<a id="sec2"></a>
## 2. Análisis exploratorio

**Qué se hace:** se grafican las frecuencias del puente sano frente a la temperatura del pavimento (Figura 1).
""")

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4))

axes[0].plot(healthy["T_pav"], healthy["f1"], ".", markersize=2, alpha=0.4)
axes[1].plot(healthy["T_pav"], healthy["f2"], ".", markersize=2, alpha=0.4)
axes[2].plot(healthy["T_pav"], healthy["f3"], ".", markersize=2, alpha=0.4)

axes[0].set_ylabel("$f_1$ (Hz)")
axes[1].set_ylabel("$f_2$ (Hz)")
axes[2].set_ylabel("$f_3$ (Hz)")
axes[0].set_title("(a)", loc="left")
axes[1].set_title("(b)", loc="left")
axes[2].set_title("(c)", loc="left")
for ax in axes:
    ax.axvline(0, color="gray", linestyle="--")     # 0 °C
    ax.set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
    ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 1, "Frecuencia frente a la temperatura del pavimento, puente sano (10-11-1997 al 04-08-1998): "
            "(a) modo 1, (b) modo 2 y (c) modo 3. La línea discontinua marca 0 °C.")
''')

md(r"""
**Qué se encontró:**

- Las dos temperaturas tienen una correlación de 0.982, pero el pavimento tiene más rango (recibe el sol directo). Las dos se comparan como entrada en la sección 5.1.
- **Sobre 0 °C**, las frecuencias bajan poco al subir la temperatura ($f_1$, de unos 4.05 a 3.90 Hz entre 0 y 30 °C); $f_2$ casi no cambia. **Bajo 0 °C**, las tres suben con fuerza: el asfalto se congela y rigidiza el tablero (Figura 1).
- Bajo 0 °C, con la misma temperatura la frecuencia cambia mucho ($f_2$, entre 5.2 y 5.8 Hz a −2 °C).
- Hay puntos aislados lejos de la nube. Hipótesis: errores de identificación.

**Conclusión:** la relación no es lineal; tiene un quiebre en 0 °C. Los puntos aislados no se quitan, porque en un monitoreo continuo tampoco se podrían revisar uno por uno.
""")

# ---------------------------------------------------------------- 3
md(r"""
---
<a id="sec3"></a>
## 3. Limpieza de los datos

### 3.1 Preparación del daño

**Qué se hace:** del 05-08-1998 al primer descenso de la pila (11-08-1998, 13:15) se instaló el sistema para bajarla. Se comparan esas mediciones con las del puente sano: con la mediana de las frecuencias entre 20 y 35 °C (Tabla 1), sobre la nube (Figura 2) y en el tiempo (Figura 3).
""")

code(r'''
# 1. Measurements of the damage preparation
preparation = data[(data["start"] >= PREP_START) & (data["start"] < DAMAGE_START)]
print(f"Preparation measurements: {len(preparation)}")

# 2. Median frequency of the healthy bridge and of the preparation, both between 20 and 35 °C
healthy_warm = healthy[(healthy["T_pav"] >= 20) & (healthy["T_pav"] <= 35)]
preparation_warm = preparation[(preparation["T_pav"] >= 20) & (preparation["T_pav"] <= 35)]
print(f"Measurements between 20 and 35 °C: healthy {len(healthy_warm)}, preparation {len(preparation_warm)}")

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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 1, "Mediana de la frecuencia con temperatura del pavimento entre 20 y 35 °C: puente "
           "sano y preparación del daño.")
''')

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for i in range(3):
    column = f"f{MODES[i]}"
    axes[i].plot(healthy["T_pav"], healthy[column], ".", markersize=2, alpha=0.3, color="tab:blue", label="Puente sano")
    axes[i].plot(preparation["T_pav"], preparation[column], ".", markersize=4, color="tab:orange",
                 label="Preparación del daño")
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
    axes[i].set_ylabel(f"$f_{MODES[i]}$ (Hz)")
    axes[i].set_title(["(a)", "(b)", "(c)"][i], loc="left")
    axes[i].grid(alpha=0.3)
axes[0].legend(markerscale=3, fontsize=8)

fig.tight_layout()
show_figure(fig, 2, "Mediciones de la preparación del daño (naranja, 05-08-1998 al 11-08-1998, 13:15) sobre las del "
            "puente sano (azul): (a) modo 1, (b) modo 2 y (c) modo 3.")
''')

code_hidden(r'''
# Three weeks before the preparation and the preparation itself
window = data[(data["start"] >= pd.Timestamp("1998-07-15")) & (data["start"] < DAMAGE_START)]

fig, axes = plt.subplots(4, 1, figsize=(12, 9), sharex=True)
axes[0].plot(window["start"], window["T_pav"], ".", markersize=2)
axes[1].plot(window["start"], window["f1"], ".", markersize=2)
axes[2].plot(window["start"], window["f2"], ".", markersize=2)
axes[3].plot(window["start"], window["f3"], ".", markersize=2)

axes[0].set_ylabel("$T_\\mathrm{pav}$ (°C)")
axes[1].set_ylabel("$f_1$ (Hz)")
axes[2].set_ylabel("$f_2$ (Hz)")
axes[3].set_ylabel("$f_3$ (Hz)")
labels = ["(a)", "(b)", "(c)", "(d)"]
for i in range(4):
    axes[i].axvspan(PREP_START, DAMAGE_START, color="tab:orange", alpha=0.2)    # preparation
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 3, "Del 15-07-1998 al primer descenso de la pila: (a) temperatura del pavimento, (b) $f_1$, (c) $f_2$ "
            "y (d) $f_3$. La franja naranja es la preparación del daño.")
''')

md(r"""
**Qué se encontró:**

- $f_2$ baja el 05-08-1998 y se queda bajo la nube del puente sano toda la preparación: −4.7 % a la misma temperatura (Tabla 1, Figura 3c).
- $f_1$ y $f_3$ suben cerca de un día (06-08-1998 y 07-08-1998) y después vuelven a sus valores sanos (Figura 3b y 3d).
- Un aumento de masa solo bajaría las frecuencias; que unas suban y otras bajen indica que cambiaron las condiciones de apoyo de la pila.

**Decisión:** las 158 mediciones de la preparación no representan al puente sano ni al daño. Se **excluyen** de todo.

### 3.2 Mediciones incompletas

**Qué se hace:** se cuentan las mediciones sin alguna de las tres frecuencias o sin alguna de las dos temperaturas.
""")

code(r'''
# Complete measurements: the three frequencies and the two temperatures
complete = (data["f1"].notna() & data["f2"].notna() & data["f3"].notna()
            & data["T_pav"].notna() & data["T_slab"].notna())
print(f"Incomplete measurements: {(~complete).sum()} of {len(data)}")
''')

md(r"""
**Decisión:** se quitan, porque sin frecuencia no hay nada que comparar y sin temperatura no se puede predecir. Las mediciones completas y fuera de la preparación son las **mediciones válidas**.
""")

# ---------------------------------------------------------------- 4
md(r"""
---
<a id="sec4"></a>
## 4. Conjuntos de entrenamiento, validación y prueba

### 4.1 Conjuntos de prueba

**Qué se hace:** se reservan tres bloques de prueba. El resto, hasta el 14-07-1998, es el **entrenamiento**.

- **Puente sano, verano:** 15-07-1998 al 04-08-1998. El daño ocurre en verano, así que prueba el puente sano en las mismas condiciones.
- **Puente sano, invierno:** dos semanas con helada, para probarlo también bajo 0 °C.
- **Puente con daño:** desde el 11-08-1998, 13:15.

Para el invierno se comparan tres pares de semanas con helada moderada (sin la helada más fría, para quedar dentro del rango del entrenamiento): cada medición bajo 0 °C que va a la prueba se le quita al entrenamiento (Tabla 2).
""")

code(r'''
TEST_START = pd.Timestamp("1998-07-15")           # start of the healthy test block in summer

# 1. Complete measurements before the summer test
before_summer = data[complete & (data["start"] < TEST_START)]

# 2. Candidate two-week periods: name, first day, day after the last day
CANDIDATES = [
    ("01-12-1997 al 14-12-1997", "1997-12-01", "1997-12-15"),
    ("15-12-1997 al 28-12-1997", "1997-12-15", "1997-12-29"),
    ("12-01-1998 al 25-01-1998", "1998-01-12", "1998-01-26"),
]

# 3. Frost in the test and frost left for training, for each candidate
rows = []
for name, first_day, end_day in CANDIDATES:
    in_test = (before_summer["start"] >= pd.Timestamp(first_day)) & (before_summer["start"] < pd.Timestamp(end_day))
    test = before_summer[in_test]
    rest = before_summer[~in_test]
    rows.append({
        "Semanas": name,
        "Mediciones válidas": len(test),
        "Bajo 0 °C en la prueba": (test["T_pav"] < 0).sum(),
        "T<sub>pav</sub> mínima (°C)": test["T_pav"].min(),
        "T<sub>pav</sub> máxima (°C)": test["T_pav"].max(),
        "Bajo 0 °C en el entrenamiento": (rest["T_pav"] < 0).sum(),
    })
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 2, "Pares de semanas candidatos para la prueba de invierno: mediciones válidas, "
           "mediciones bajo 0 °C, rango de temperatura del pavimento y mediciones bajo 0 °C que quedarían en el "
           "entrenamiento.", decimals=1)
''')

md(r"""
**Qué se encontró:** con el 01-12-1997 o el 12-01-1998, la prueba tendría más helada (152 y 144 mediciones bajo 0 °C), pero al entrenamiento le quedarían 573 y 581. Con el 15-12-1997, la prueba tiene 82 y al entrenamiento le quedan 643.

**Decisión:** la prueba de invierno va del **15-12-1997 al 28-12-1997**: deja más helada para ajustar los modelos y aun así prueba el puente sano bajo 0 °C (Tabla 3, Figura 4).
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

# 2. Valid measurements: complete and not in the preparation (section 3)
data["valid"] = complete & (data["block"] != "Preparación del daño")
''')

code_hidden(r'''
# Table of the blocks
BLOCK_USE = {
    "Entrenamiento": "Ajustar y comparar los modelos",
    "Prueba, puente sano (invierno)": "Solo evaluación: no debe indicar daño",
    "Prueba, puente sano (verano)": "Solo evaluación: no debe indicar daño",
    "Preparación del daño": "Excluida (sección 3.1)",
    "Prueba, con daño": "Solo evaluación: cuánto tarda en detectar",
}
rows = []
for block in BLOCK_USE:
    block_data = data[data["block"] == block]
    valid_data = block_data[block_data["valid"]]
    rows.append({
        "Bloque": block,
        "Desde": block_data["start"].min().strftime("%d-%m-%Y"),
        "Hasta": block_data["start"].max().strftime("%d-%m-%Y"),
        "Mediciones": len(block_data),
        "Válidas": len(valid_data),
        "T<sub>pav</sub> mínima (°C)": valid_data["T_pav"].min(),
        "T<sub>pav</sub> máxima (°C)": valid_data["T_pav"].max(),
        "Uso": BLOCK_USE[block],
    })
show_table(pd.DataFrame(rows), 3, "Bloques de tiempo: fechas, mediciones, mediciones válidas, rango de temperatura "
           "del pavimento de las mediciones válidas y uso.", decimals=1)
''')

code_hidden(r'''
COLORS = {"Entrenamiento": "tab:blue", "Prueba, puente sano (invierno)": "tab:purple",
          "Prueba, puente sano (verano)": "tab:green",
          "Preparación del daño": "tab:orange", "Prueba, con daño": "tab:red"}

fig, ax = plt.subplots(figsize=(12, 3.5))
for block in BLOCK_USE:
    block_data = data[data["block"] == block]
    ax.plot(block_data["start"], block_data["T_pav"], ".", markersize=1.5, color=COLORS[block], label=block)
ax.axhline(0, color="gray", linestyle="--")
ax.set_ylabel("$T_\\mathrm{pav}$ (°C)")
ax.legend(markerscale=6, fontsize=8, loc="upper left")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 4, "Temperatura del pavimento del 10-11-1997 al 10-09-1998, por bloque. La línea discontinua marca "
            "0 °C.")
''')

md(r"""
**Qué se encontró:**

- El entrenamiento va de noviembre a mediados de julio (con un vacío en mayo) y cubre de −6.7 a 40.4 °C. Los bloques de prueba quedan dentro de ese rango (Tabla 3, Figura 4). Con la losa, solo 4 mediciones de prueba lo superan, por menos de 1.2 °C.
- **Limitaciones:** la prueba de invierno solo tiene helada moderada, y el daño solo se puede probar en verano.

### 4.2 Validación: ¿por qué no un k-fold aleatorio?

**Qué se hace:** los modelos se comparan con **validación cruzada de $k$ folds** dentro del entrenamiento: cada fold se predice con un modelo ajustado con los otros $k-1$. Para ver si los folds pueden ser aleatorios, se predice cada frecuencia copiando el valor de la hora anterior (Tabla 4).
""")

code(r'''
training = data[(data["block"] == "Entrenamiento") & data["valid"]].copy()

# 1. Hours between each measurement and the previous one
hours_since_previous = training["start"].diff().dt.total_seconds() / 3600
consecutive = hours_since_previous <= 1.5

# 2. Error when each frequency is predicted with the one of the previous hour
rows = []
for mode in MODES:
    column = f"f{mode}"
    change = training[column].diff()[consecutive]          # frequency minus the one of the previous hour
    rows.append({
        "Modo": mode,
        "Desviación estándar de la frecuencia (Hz)": training[column].std(),
        "Error al copiar la hora anterior (Hz)": np.sqrt(np.mean(change ** 2)),
    })
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 4, "Variación de cada frecuencia en el entrenamiento y error (raíz del error "
           "cuadrático medio) al predecirla con la medición de la hora anterior.")
''')

md(r"""
**Qué se encontró:** copiar la hora anterior ya da 0.025 Hz de error en $f_1$, la cuarta parte de su variación (0.099 Hz). En un k-fold aleatorio, casi cada medición de validación tendría a su vecina en el ajuste, y el error medido sería optimista.

**Decisión:** los folds se forman con **bloques de tiempo**.

### 4.3 Tamaño del bloque

**Qué se hace:** se cuentan los episodios de helada del entrenamiento (para no partirlos) y se compara cuánta helada recibe cada fold con bloques de una semana o de un mes, repartidos por turnos en $k = 5$ folds (Tabla 5, Figura 5).
""")

code(r'''
# 1. Frost episodes: consecutive measurements with T_pav below 0 °C (all training measurements, in time order)
training_all = data[data["block"] == "Entrenamiento"]
episode_hours = []
episode_start = None
previous_start = None
for _, row in training_all.iterrows():
    if row["T_pav"] < 0:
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

code(r'''
N_FOLDS = 5
first_date = training["start"].min().normalize()      # midnight of the first day (Monday 10-11-1997)

# 1. Weekly blocks: week counted from the first measurement
week = (training["start"] - first_date).dt.days // 7
training["fold"] = week % N_FOLDS + 1

# 2. Monthly blocks, for comparison: month counted from the first month
month = (training["start"].dt.year - first_date.year) * 12 + training["start"].dt.month - first_date.month
monthly_fold = month % N_FOLDS + 1

# 3. Measurements below 0 °C in each fold
below_zero = training["T_pav"] < 0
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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 5, "Mediciones válidas y mediciones bajo 0 °C de cada fold, con bloques de una "
           "semana y de un mes repartidos por turnos.")
''')

code_hidden(r'''
FOLD_COLORS = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]

fig, ax = plt.subplots(figsize=(12, 3.5))
for fold in range(1, N_FOLDS + 1):
    fold_data = training[training["fold"] == fold]
    ax.plot(fold_data["start"], fold_data["T_pav"], ".", markersize=1.5, color=FOLD_COLORS[fold - 1], label=f"Fold {fold}")
ax.axhline(0, color="gray", linestyle="--")
ax.set_ylabel("$T_\\mathrm{pav}$ (°C)")
ax.legend(markerscale=6, fontsize=8, ncol=5, loc="upper left")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 5, "Temperatura del pavimento en el entrenamiento, coloreada por fold (bloques de una semana "
            "repartidos por turnos). La línea discontinua marca 0 °C.")
''')

md(r"""
**Qué se encontró:**

- Con bloques de un día, 7 episodios de helada quedarían partidos.
- Con meses, la helada cae casi entera en los folds 2, 3 y 4 (Tabla 5). Con semanas, todos los folds tienen entre 101 y 207 mediciones bajo 0 °C (Figura 5).
- **Limitación:** el episodio más largo (8.6 días) y los que cruzan un cambio de semana quedan partidos.

**Decisión:** validación cruzada con **bloques de una semana repartidos por turnos en 5 folds**.

### 4.4 Métrica

El **residuo** de cada modo $m$ y medición $i$ y el error de un modelo (**RMSE**, raíz del error cuadrático medio, en Hz) son:

$$
r_{m,i} = f_{m,i} - \hat{f}_{m,i}
\tag{1}
$$

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} r_{m,i}^2}
\tag{2}
$$

donde $f_{m,i}$ es la frecuencia medida, $\hat{f}_{m,i}$ la predicha por un modelo ajustado sin el fold de la medición $i$ y $n$ el número de mediciones. El RMSE se calcula por modo, en total y por separado bajo y sobre 0 °C: las mediciones bajo 0 °C son solo el 16 % del entrenamiento y el total escondería su error.
""")

# ---------------------------------------------------------------- 5
md(r"""
---
<a id="sec5"></a>
## 5. Entrenamiento y evaluación de modelos

Cada modelo se entrena y se evalúa con la validación cruzada por semanas (sección 4). Se empieza por el más simple y se agrega complejidad solo cuando los residuos lo piden.

### 5.1 Regresión lineal con dos pendientes

**Qué se hace:** por el quiebre de la Figura 1, el primer modelo es una regresión lineal con la temperatura y la **temperatura bajo cero**, $\min(T, 0)$:

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0)
\tag{3}
$$

donde $\hat{f}_m$ es la frecuencia predicha del modo $m$, $\beta_0$ la frecuencia a 0 °C, $\beta_1$ la pendiente sobre 0 °C y $\beta_2$ su cambio bajo 0 °C (la pendiente bajo 0 °C es $\beta_1 + \beta_2$). $T$ es la temperatura de entrada: se ajusta con $T_\text{pav}$ y con $T_\text{losa}$, y se compara con una **referencia** que predice siempre la media de la frecuencia (Tablas 6 y 7, Figuras 6 y 7).
""")

code(r'''
# 1. New variable: temperature below 0 °C (0 when the temperature is positive)
training["T_pav_below_zero"] = np.minimum(training["T_pav"], 0)
training["T_slab_below_zero"] = np.minimum(training["T_slab"], 0)


# 2. Week-blocked cross-validation (section 4): out-of-fold prediction of every training measurement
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
MODELS = [("Media", "Media", ["T_pav"], "mean"),
          ("Dos pendientes, T<sub>pav</sub>", "Lineal", ["T_pav", "T_pav_below_zero"], "pavement_2s"),
          ("Dos pendientes, T<sub>losa</sub>", "Lineal", ["T_slab", "T_slab_below_zero"], "slab_2s")]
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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 6, "RMSE (Ec. 2) de la validación cruzada por semanas: media y regresión lineal con "
           "dos pendientes (Ec. 3), con la temperatura del pavimento o de la losa.")
''')

code(r'''
# Slopes of the two-slope model (Eq. 3), fitted with all the training measurements
rows = []
for mode in MODES:
    for temperature_label, features in [("Pavimento", ["T_pav", "T_pav_below_zero"]),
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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 7, "Coeficientes del modelo de dos pendientes (Ec. 3) ajustado con todo el "
           "entrenamiento.", decimals=4)
''')

code_hidden(r'''
# Fitted lines of the two-slope model (Eq. 3) over the measurements
#    (temperature column, its below-zero column, axis label)
TEMPERATURES = [("T_pav", "T_pav_below_zero", "Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)"),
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

code_hidden(r'''
fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharey="col")

for i in range(3):
    mode = MODES[i]
    # Row 1: pavement temperature
    axes[0][i].plot(training["T_pav"], training[f"res_pavement_2s_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[0][i].set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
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
**Qué se encontró:**

- Con el pavimento, el RMSE baja de 0.099 a 0.041 Hz en $f_1$, de 0.120 a 0.086 Hz en $f_2$ y de 0.250 a 0.121 Hz en $f_3$ (Tabla 6).
- Bajo 0 °C la pendiente es unas 20 veces mayor en $f_1$ (−0.090 frente a −0.005 Hz/°C) y en $f_2$ cambia de signo (Tabla 7, Figura 6).
- Bajo 0 °C el error sigue siendo de dos a tres veces el de sobre 0 °C. Bajo −3 °C los residuos son negativos (las frecuencias se estabilizan), y entre −2 y 3 °C hay residuos positivos grandes, hasta 0.4 Hz en $f_2$ y $f_3$ (Figura 7).
- La losa es apenas mejor (0.001 a 0.005 Hz) y deja residuos con la misma forma.

**Conclusión:** cerca de 0 °C, con la misma temperatura, unas veces el puente está mucho más rígido que otras. La temperatura del momento no basta para distinguirlo.
""")

# ---------------------------------------------------------------- 5.2
md(r"""
### 5.2 Historia de la temperatura

**Hipótesis:** si el puente viene de días de helada, sigue frío y rígido aunque el pavimento ya esté cerca de 0 °C. Entonces, cerca de 0 °C, el residuo de la sección 5.1 debería ser mayor cuanto más fría haya sido la temperatura de las horas anteriores.

**Qué se hace:** se calcula la **temperatura media de las últimas $w$ horas**:

$$
\bar{T}_{w,i} = \frac{1}{n_{w,i}} \sum_{j\,:\; t_i - w < t_j \le t_i} T_j
\tag{4}
$$

donde $T_j$ es la temperatura de la medición $j$, $t_j$ su hora y $n_{w,i}$ el número de mediciones con temperatura en las últimas $w$ horas. Usa solo la medición actual y las anteriores, con todas las mediciones que tienen temperatura. Con las mediciones entre −2 y 3 °C se grafica el residuo frente a $\bar{T}_{24}$ (Figura 8) y se calcula su correlación con $\bar{T}_w$ para ventanas de 6 h a una semana (Tabla 8).
""")

code(r'''
# 1. Mean temperature of the last w hours (Eq. 4), with all the measurements in time order
WINDOWS = [6, 12, 24, 48, 72, 168]
for w in WINDOWS:
    data[f"T_pav_mean_{w}h"] = data.rolling(f"{w}h", on="start")["T_pav"].mean()
    data[f"T_slab_mean_{w}h"] = data.rolling(f"{w}h", on="start")["T_slab"].mean()

    # Same values for the training measurements (training keeps the row labels of data)
    training[f"T_pav_mean_{w}h"] = data.loc[training.index, f"T_pav_mean_{w}h"]
    training[f"T_slab_mean_{w}h"] = data.loc[training.index, f"T_slab_mean_{w}h"]

# 2. Training measurements near 0 °C (from -2 to 3 °C), with each temperature
near_zero_pavement = (training["T_pav"] >= -2) & (training["T_pav"] <= 3)
near_zero_slab = (training["T_slab"] >= -2) & (training["T_slab"] <= 3)
near_pavement = training[near_zero_pavement]
near_slab = training[near_zero_slab]
print(f"Measurements near 0 °C: pavement {near_zero_pavement.sum()}, slab {near_zero_slab.sum()}")

# 3. Correlation between the residual of the two-slope model and the mean of the last w hours, near 0 °C
rows = []
for temperature_label, prefix, short_name, near_data in [("Pavimento", "T_pav", "pavement_2s", near_pavement),
                                                          ("Losa", "T_slab", "slab_2s", near_slab)]:
    for w in WINDOWS:
        row = {"Temperatura": temperature_label, "Ventana, w (h)": w}
        for mode in MODES:
            residuals = near_data[f"res_{short_name}_f{mode}"]
            row[f"f{mode}"] = residuals.corr(near_data[f"{prefix}_mean_{w}h"])
        rows.append(row)
''')

code_hidden(r'''
fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharey="col")
for i in range(3):
    mode = MODES[i]
    # Row 1: pavement temperature
    axes[0][i].plot(near_pavement["T_pav_mean_24h"], near_pavement[f"res_pavement_2s_f{mode}"], ".",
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

code_hidden(r'''
show_table(pd.DataFrame(rows), 8, "Correlación entre el residuo del modelo de dos pendientes (Ec. 3) y la "
           "temperatura media de las últimas $w$ horas (Ec. 4), en las mediciones con temperatura entre −2 y 3 °C.",
           decimals=2)
''')

md(r"""
**Qué se encontró:**

- **La hipótesis se cumple con el pavimento** (Figura 8a–c): si la media de las últimas 24 h fue negativa, los residuos son casi siempre positivos (en $f_1$, hasta 0.15 Hz); si fue positiva, quedan alrededor de 0. El efecto tiene un quiebre en 0 °C, como en la sección 5.1.
- La correlación es negativa en todos los casos y crece con la ventana: en $f_2$, de −0.13 con 6 h a −0.51 con una semana (Tabla 8). Con la losa es más débil.
- No lo explica todo: en $f_2$ quedan residuos de 0 y de 0.3 Hz con la misma $\bar{T}_{24}$ (Figura 8b).

**Decisión:** el modelo necesita la **historia de la temperatura**. Falta decidir qué ventanas y con qué forma.
""")

# ---------------------------------------------------------------- 5.3
md(r"""
### 5.3 Regresión lineal con la historia de la temperatura

**Qué se hace:** a la historia se le da la misma forma que a la temperatura del momento, con un quiebre en 0 °C:

$$
\hat{f}_m = \beta_0 + \beta_1 \, T + \beta_2 \, \min(T, 0) + \beta_3 \, \bar{T}_w + \beta_4 \, \min(\bar{T}_w, 0)
\tag{5}
$$

donde $\bar{T}_w$ es la media de las últimas $w$ horas (Ec. 4), $\beta_3$ su pendiente y $\beta_4$ su cambio cuando la media es negativa. Se prueba cada ventana por separado y todas juntas, con las dos temperaturas (Tabla 9), y se miran los residuos de la mejor opción de cada modo (Figura 9).
""")

code(r'''
# 1. History below 0 °C: min(mean of the last w hours, 0), with each temperature
for w in WINDOWS:
    training[f"T_pav_mean_{w}h_below_zero"] = np.minimum(training[f"T_pav_mean_{w}h"], 0)
    training[f"T_slab_mean_{w}h_below_zero"] = np.minimum(training[f"T_slab_mean_{w}h"], 0)


# 2. Input variables: two slopes (section 5.1) plus the history of the given windows (Eq. 5)
def linear_features(prefix, windows):
    features = [prefix, f"{prefix}_below_zero"]
    for w in windows:
        features.append(f"{prefix}_mean_{w}h")
        features.append(f"{prefix}_mean_{w}h_below_zero")
    return features


# 3. Options: no history (section 5.1), one window, all the windows
OPTIONS = [("Dos pendientes (sección 5.1)", [])]
for w in WINDOWS:
    OPTIONS.append((f"+ ventana de {w} h", [w]))
OPTIONS.append(("+ todas las ventanas", WINDOWS))

# 4. Validation RMSE (Eq. 2) of each option, in each mode and with each temperature
TEMPERATURE_PREFIXES = [("Pavimento", "T_pav"), ("Losa", "T_slab")]
rows = []
for temperature_label, prefix in TEMPERATURE_PREFIXES:
    for option_label, windows in OPTIONS:
        row = {"Temperatura": temperature_label, "Variables": option_label}
        for mode in MODES:
            predictions = cross_validate("Lineal", linear_features(prefix, windows), mode)
            row[f"RMSE f{mode} (Hz)"] = rmse(training[f"f{mode}"] - predictions)
        rows.append(row)
linear_table = pd.DataFrame(rows)
''')

code_hidden(r'''
show_table(linear_table, 9, "RMSE total (Ec. 2) de la validación cruzada por semanas de la regresión lineal con "
           "dos pendientes (Ec. 3) más la historia de la temperatura (Ec. 5), con cada ventana o con todas.",
           decimals=4)
''')

code(r'''
# 1. Best option of each mode with the pavement temperature (Table 9), without the two-slope model
best_linear = {}
for mode in MODES:
    column = f"RMSE f{mode} (Hz)"
    pavement_rows = linear_table[(linear_table["Temperatura"] == "Pavimento")
                                 & (linear_table["Variables"] != "Dos pendientes (sección 5.1)")]
    best_row = pavement_rows.loc[pavement_rows[column].idxmin()]
    for option_label, windows in OPTIONS:
        if option_label == best_row["Variables"]:
            best_linear[mode] = (option_label, windows)

    # Out-of-fold residuals (Eq. 1) of that option
    predictions = cross_validate("Lineal", linear_features("T_pav", best_linear[mode][1]), mode)
    training[f"res_linear_history_f{mode}"] = training[f"f{mode}"] - predictions

# 2. Mean residual of the coldest measurements (below -3 °C)
coldest = training["T_pav"] < -3
print(f"Measurements below -3 °C: {coldest.sum()}")
for mode in MODES:
    mean_residual = training.loc[coldest, f"res_linear_history_f{mode}"].mean()
    print(f"f{mode}: best option '{best_linear[mode][0]}', mean residual below -3 °C = {mean_residual:+.3f} Hz")
''')

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T_pav"], training[f"res_linear_history_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 9, "Residuos fuera del fold (Ec. 1) de la mejor regresión lineal con historia de cada modo "
            "(Tabla 9, pavimento) frente a la temperatura: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua "
            "marca 0 °C y la punteada −3 °C.")
''')

md(r"""
**Qué se encontró:**

- Con el pavimento, la historia baja el RMSE de $f_2$ de 0.0856 a 0.0622 Hz (−27 %, todas las ventanas), el de $f_1$ de 0.0406 a 0.0367 Hz (−10 %, 72 h) y el de $f_3$ de 0.1213 a 0.1142 Hz (−6 %, 72 h) (Tabla 9).
- Con la historia, el pavimento es mejor o igual que la losa en los tres modos.
- Bajo −3 °C (74 mediciones) los residuos siguen negativos: −0.102 Hz en $f_1$ y −0.212 Hz en $f_3$. En $f_1$ los residuos también suben sobre unos 25 °C (Figura 9).

**Decisión:** desde aquí se usa solo la **temperatura del pavimento**.

### 5.4 Índice de congelamiento

**Hipótesis:** bajo 0 °C, la rigidez depende de cuánto se ha congelado el pavimento en profundidad, es decir, del frío acumulado.

**Qué se hace:** se calcula el **índice de congelamiento** (°C·h) y se agrega $\sqrt{I}$ a la mejor regresión de cada modo, porque la profundidad congelada crece aproximadamente con $\sqrt{I}$ (ecuación de Stefan) (Tabla 10):

$$
I_i = \max\left(0,\; I_{i-1} - T_{\text{pav},i} \, \Delta t_i\right)
\tag{6}
$$

donde $I_i$ es el índice en la medición $i$, $T_{\text{pav},i}$ la temperatura del pavimento y $\Delta t_i$ las horas desde la medición anterior. Crece bajo 0 °C, baja con el deshielo y nunca es negativo.
""")

code(r'''
# 1. Freezing index (Eq. 6), with all the measurements in time order
freezing_index = []
index_value = 0
previous_start = None
for _, row in data.iterrows():
    if previous_start is not None and not np.isnan(row["T_pav"]):
        hours = (row["start"] - previous_start).total_seconds() / 3600
        index_value = max(0, index_value - row["T_pav"] * hours)
    freezing_index.append(index_value)
    previous_start = row["start"]
data["freezing_index"] = freezing_index
training["sqrt_freezing_index"] = np.sqrt(data.loc[training.index, "freezing_index"])

# 2. Best linear option of each mode, without and with the square root of the index
rows = []
for mode in MODES:
    option_label, windows = best_linear[mode]
    features = linear_features("T_pav", windows)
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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 10, "Mejor regresión lineal con historia de cada modo (Tabla 9, pavimento), sin y "
           "con la raíz del índice de congelamiento (Ec. 6): RMSE de la validación cruzada por semanas (Ec. 2) y "
           "residuo medio de las mediciones bajo −3 °C.", decimals=4)
''')

md(r"""
**Qué se encontró:** el índice empeora el RMSE de $f_1$ (de 0.0367 a 0.0388 Hz) y de $f_3$ (de 0.1142 a 0.1166 Hz), casi no cambia el de $f_2$, y los residuos bajo −3 °C siguen negativos (Tabla 10).

**Decisión:** no se usa el índice de congelamiento. A la regresión lineal le falta aplanarse con el frío intenso y curvarse con el calor, y hay que darle a mano la forma de cada término. Se prueba un modelo que aprenda la forma por sí solo.
""")

# ---------------------------------------------------------------- 5.5
md(r"""
### 5.5 Red neuronal

**Qué se hace:** se prueba una **red neuronal** (perceptrón multicapa). Cada neurona calcula

$$
z = g\left(b + \sum_{j} w_j \, x_j\right), \qquad g(u) = \max(0, u)
\tag{7}
$$

donde $x_j$ son sus entradas, $w_j$ sus pesos, $b$ su sesgo y $g$ la activación ReLU. Cada neurona aporta un quiebre, así que la red forma la curva sin que se le diga dónde está el quiebre ni qué ventana usar.

- **Entradas:** $T_\text{pav}$ y sus medias de 6, 12, 24, 48, 72 y 168 h (sin las partes bajo cero), estandarizadas, igual que la frecuencia, con los folds de ajuste.
- **Hiperparámetros:** capas ocultas (una de 10 o 30; dos de 30, 50 o 100; tres de 30 o 50) y `alpha`, la penalización de los pesos grandes (0.0001, 0.01, 0.1 o 1).
- Parada temprana con el 10 % de los folds de ajuste y semilla 42. Los resultados se guardan en un archivo para no repetir el cálculo.

Se evalúa con la misma validación cruzada (Tabla 11, Figura 10).
""")

code(r'''
# 1. Week-blocked cross-validation (section 4) of a neural network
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
FLEXIBLE_FEATURES = ["T_pav"]
for w in WINDOWS:
    FLEXIBLE_FEATURES.append(f"T_pav_mean_{w}h")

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
''')

code_hidden(r'''
show_table(mlp_table, 11, "RMSE total (Ec. 2) de la validación cruzada por semanas de la red neuronal con cada "
           "combinación de hiperparámetros, temperatura del pavimento.", decimals=4)
''')

code(r'''
# Out-of-fold residuals of the best network of each mode (Table 11)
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
''')

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T_pav"], training[f"res_mlp_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 10, "Residuos fuera del fold (Ec. 1) de la mejor red neuronal de cada modo (Tabla 11) frente a la "
            "temperatura del pavimento: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua marca 0 °C y la "
            "punteada −3 °C.")
''')

md(r"""
**Qué se encontró:**

- La red es mejor que la regresión lineal en $f_1$ (0.0274 frente a 0.0367 Hz, −25 %) y en $f_3$ (0.1025 frente a 0.1142 Hz, −10 %). En $f_2$ sigue ganando la regresión (0.0622 frente a 0.0657 Hz) (Tabla 11).
- El residuo medio bajo −3 °C pasa de −0.102 a −0.031 Hz en $f_1$ y de −0.212 a −0.101 Hz en $f_3$, y desaparece la curvatura de $f_1$ con el calor (Figura 10).
- `alpha` = 1 empeora siempre; las redes de dos o tres capas son mejores que las de una. Cerca de 0 °C sigue la dispersión.

**Conclusión:** un modelo flexible mejora $f_1$ y $f_3$. Se prueba otro de distinta naturaleza.
""")

# ---------------------------------------------------------------- 5.6
md(r"""
### 5.6 Random forest

**Qué se hace:** el congelamiento puede producir cambios bruscos de rigidez, y la red forma transiciones suaves. Se prueba un **random forest**, que divide las variables por rangos. Cada **árbol de regresión** divide las mediciones con preguntas sobre una variable (por ejemplo, "¿$\bar{T}_{72}$ < −0.5 °C?") hasta llegar a grupos pequeños, las **hojas**, y predice la media de la hoja. El random forest promedia $B$ árboles:

$$
\hat{f}_m = \frac{1}{B} \sum_{b=1}^{B} h_b(\mathbf{x})
\tag{8}
$$

donde $h_b(\mathbf{x})$ es la predicción del árbol $b$ para las entradas $\mathbf{x}$.

- Cada árbol usa una muestra al azar de las mediciones y, en cada división, unas pocas variables al azar.
- **Entradas:** las mismas de la red. $B$ = 200 árboles, semilla 42.
- **Hiperparámetros:** mínimo de mediciones por hoja (1, 5, 10, 20 o 50) y variables por división (1, 3, 5 o 7).
- **Limitación:** fuera del rango del entrenamiento predice un valor constante; las temperaturas de prueba quedan dentro del rango (sección 4.1).

Se evalúa con la misma validación cruzada (Tabla 12, Figura 11).
""")

code(r'''
# 1. Week-blocked cross-validation (section 4) of a random forest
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
''')

code_hidden(r'''
show_table(forest_table, 12, "RMSE total (Ec. 2) de la validación cruzada por semanas del random forest con cada "
           "combinación de hiperparámetros, temperatura del pavimento.", decimals=4)
''')

code(r'''
# Out-of-fold residuals of the best forest of each mode (Table 12)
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
''')

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharex=True)
for i in range(3):
    mode = MODES[i]
    axes[i].plot(training["T_pav"], training[f"res_forest_f{mode}"], ".", markersize=2, alpha=0.4)
    axes[i].axhline(0, color="black", linewidth=1)
    axes[i].axvline(0, color="gray", linestyle="--")
    axes[i].axvline(-3, color="tab:red", linestyle=":")
    axes[i].set_xlabel("Temperatura del pavimento, $T_\\mathrm{pav}$ (°C)")
    axes[i].set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
    axes[i].set_title(labels[i], loc="left")
    axes[i].grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 11, "Residuos fuera del fold (Ec. 1) del mejor random forest de cada modo (Tabla 12) frente a la "
            "temperatura del pavimento: (a) $f_1$, (b) $f_2$, (c) $f_3$. La línea discontinua marca 0 °C y la "
            "punteada −3 °C.")
''')

md(r"""
**Qué se encontró:**

- El mejor random forest queda cerca de la red: 0.0268 Hz en $f_1$ (red: 0.0274), 0.0658 Hz en $f_2$ (red: 0.0657) y 0.1002 Hz en $f_3$ (red: 0.1025). En $f_2$ sigue ganando la regresión lineal (0.0622 Hz) (Tabla 12).
- Con el frío intenso se queda corto: residuo medio bajo −3 °C de +0.037 Hz en $f_1$ y +0.086 Hz en $f_3$, porque cada hoja predice una media (Figura 11).
- Con una variable por división es el peor; con 5 o 7, el mejor. Con hojas de 50 empeora.

**Conclusión:** en $f_1$ y $f_3$ los tres tipos de modelo difieren en milésimas de Hz. Hace falta un criterio para elegir.
""")

# ---------------------------------------------------------------- 6
md(r"""
---
<a id="sec6"></a>
## 6. Modelo seleccionado para cada frecuencia

**Qué se hace:** el RMSE cambia de un fold a otro, así que el menor RMSE puede ganar por azar. La **regla de un error estándar** elige el modelo más simple que cumple

$$
\text{RMSE}_j \le \text{RMSE}_{\min} + \frac{s_{\min}}{\sqrt{k}}
\tag{9}
$$

donde $\text{RMSE}_j$ es el del modelo $j$, $\text{RMSE}_{\min}$ el menor de todos, $s_{\min}$ la desviación estándar del RMSE de ese mejor modelo entre folds y $k = 5$. El lado derecho es el **umbral**.

- **Candidatos:** 8 regresiones lineales (Tabla 9, pavimento), 28 redes (Tabla 11) y 20 random forest (Tabla 12).
- **Orden de simplicidad:** tipo de modelo (lineal, red, random forest); dentro del tipo, menos parámetros (redes: pesos y sesgos, Ec. 7) u hojas más grandes; si hay empate, menor RMSE.

Se aplica en cada modo (Tabla 13, Figura 12).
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
# 2a. Linear options (Table 9, pavement)
for option_label, windows in OPTIONS:
    table_row = linear_table[(linear_table["Temperatura"] == "Pavimento") & (linear_table["Variables"] == option_label)]
    n_parameters = len(linear_features("T_pav", windows)) + 1
    candidate = {"Modelo": "Lineal, " + option_label, "Tipo": "Regresión lineal", "Orden": 1,
                 "Tamaño": n_parameters, "windows": windows, "Neuronas": "", "alpha": 0, "Hoja": 0, "Variables": 0}
    for mode in MODES:
        candidate[f"RMSE f{mode} (Hz)"] = table_row[f"RMSE f{mode} (Hz)"].iloc[0]
    candidates.append(candidate)
# 2b. Networks (Table 11)
for _, table_row in mlp_table.iterrows():
    layers_label = table_row["Neuronas por capa oculta"]
    n_parameters = count_mlp_parameters(len(FLEXIBLE_FEATURES), HIDDEN_LAYERS[layers_label])
    candidate = {"Modelo": f"Red {layers_label}, alpha = {table_row['alpha']:g}", "Tipo": "Red neuronal",
                 "Orden": 2, "Tamaño": n_parameters, "windows": [], "Neuronas": layers_label,
                 "alpha": table_row["alpha"], "Hoja": 0, "Variables": 0}
    for mode in MODES:
        candidate[f"RMSE f{mode} (Hz)"] = table_row[f"RMSE f{mode} (Hz)"]
    candidates.append(candidate)
# 2c. Random forests (Table 12): larger leaves = shorter trees = simpler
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
        return cross_validate("Lineal", linear_features("T_pav", candidate["windows"]), mode)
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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 13, "Regla de un error estándar (Ec. 9) en cada modo: candidato con menor RMSE, "
           "desviación estándar de su RMSE entre folds, umbral, número de candidatos bajo el umbral y modelo "
           "elegido.", decimals=4)
''')

code_hidden(r'''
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
**Qué se encontró** (Tabla 13, Figura 12):

- **$f_1$:** el menor RMSE es de un random forest (0.0268 Hz), pero varía mucho entre folds y el umbral queda en 0.0299 Hz. Bajo el umbral hay 26 candidatos, ninguno lineal; el más simple es la red de dos capas de 30.
- **$f_2$:** bajo el umbral (0.0638 Hz) solo están la regresión con todas las ventanas (0.0622 Hz) y la de una semana (0.0628 Hz, 5 parámetros), que es la más simple.
- **$f_3$:** bajo el umbral (0.1016 Hz) solo hay 4 random forest; se elige el de hojas más grandes.

**Decisión:** con la temperatura del pavimento, el modelo de cada modo es:

**Tabla 14.** Modelo elegido para cada modo.

| Modo | Modelo | Variables de entrada | Hiperparámetros | RMSE de validación (Hz) |
|---|---|---|---|---|
| $f_1$ | Red neuronal (Ec. 7) | $T_\text{pav}$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$ | Dos capas de 30, `alpha` = 0.01 | 0.0291 |
| $f_2$ | Regresión lineal (Ec. 5) | $T_\text{pav}$, $\min(T_\text{pav}, 0)$, $\bar{T}_{168}$, $\min(\bar{T}_{168}, 0)$ | — | 0.0628 |
| $f_3$ | Random forest (Ec. 8) | $T_\text{pav}$, $\bar{T}_6$, $\bar{T}_{12}$, $\bar{T}_{24}$, $\bar{T}_{48}$, $\bar{T}_{72}$, $\bar{T}_{168}$ | 200 árboles, mínimo 20 por hoja, 7 variables por división | 0.1015 |
""")

# ---------------------------------------------------------------- 7
md(r"""
---
<a id="sec7"></a>
## 7. Algoritmo de detección de daño

El algoritmo convierte los residuos de los tres modelos en una alarma. Se construye y se calibra solo con el entrenamiento.

### 7.1 Residuos del puente sano

**Qué se hace:** se calculan los residuos fuera del fold (Ec. 1) del modelo elegido de cada modo (Tabla 14). Como no se sabe qué modo cambiará con el daño, se usan los tres. Para juntarlos se mira su escala, su correlación (Tabla 15) y su distribución (Figura 13).
""")

code(r'''
# 1. Out-of-fold residuals (Eq. 1) of the chosen model of each mode (Table 14)
for mode in MODES:
    training[f"residual_f{mode}"] = training[f"f{mode}"] - predict_candidate(chosen_models[mode], mode)

# 2. The three residuals of every training measurement
RESIDUAL_COLUMNS = ["residual_f1", "residual_f2", "residual_f3"]
training_residuals = training[RESIDUAL_COLUMNS]
''')

code_hidden(r'''
# Standard deviation of each mode and correlation between modes
correlation = training_residuals.corr()
rows = []
for mode in MODES:
    column = f"residual_f{mode}"
    row = {"Modo": mode, "Desv. est. (Hz)": training_residuals[column].std()}
    for other_mode in MODES:
        row[f"Correlación con f{other_mode}"] = correlation.loc[column, f"residual_f{other_mode}"]
    rows.append(row)
show_table(pd.DataFrame(rows), 15, "Desviación estándar del residuo (Ec. 1) de cada modo y correlación entre los "
           "residuos de los tres modos, en el entrenamiento (fuera del fold).", decimals=3)
''')

code_hidden(r'''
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
show_figure(fig, 13, "Histograma de los residuos fuera del fold (Ec. 1) del entrenamiento, con la curva normal de "
            "la misma media y desviación estándar: arriba con eje vertical lineal ((a) $f_1$, (b) $f_2$, "
            "(c) $f_3$) y abajo con eje vertical logarítmico, para ver las colas ((d) $f_1$, (e) $f_2$, (f) $f_3$).")
''')

md(r"""
**Qué se encontró:**

- **Escalas distintas:** la desviación estándar de $f_3$ es unas 3.5 veces la de $f_1$ (Tabla 15). Sumados tal cual, $f_3$ dominaría.
- **Algo correlacionados:** de 0.19 a 0.26 (Tabla 15).
- **No son normales:** el centro es más estrecho y las colas más pesadas que las de una normal; del 1.2 al 1.8 % de los residuos está a más de 3 desviaciones estándar (normal: 0.27 %) (Figura 13).

**Decisión:** los tres residuos se juntan con la distancia de Mahalanobis.

### 7.2 Indicador: distancia de Mahalanobis

**Qué se hace:** la **distancia de Mahalanobis** mide qué tan lejos está el vector de residuos de una medición del comportamiento del puente sano, en unidades de su variación y descontando lo que los modos tienen en común:

$$
D_i^2 = \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)^\top \mathbf{S}^{-1} \left(\mathbf{r}_i - \bar{\mathbf{r}}\right)
\tag{10}
$$

donde $\mathbf{r}_i = (r_{1,i}, r_{2,i}, r_{3,i})$ es el vector de residuos de la medición $i$ (Ec. 1), y $\bar{\mathbf{r}}$ y $\mathbf{S}$ su media y su matriz de covarianza en el entrenamiento. Con residuos normales, $D^2$ del puente sano tendría media 3. Se calcula para el entrenamiento.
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


training["D2"] = mahalanobis_squared(training)
print(f"Training D2: mean {training['D2'].mean():.2f}, median {training['D2'].median():.2f}, "
      f"maximum {training['D2'].max():.1f}")
''')

md(r"""
**Qué se encontró:** en el entrenamiento, $D^2$ tiene media 3.00, pero mediana 1.24 y máximo de unos 118. Casi todas las horas tienen $D^2$ pequeño y unas pocas, aisladas, muy grande (los puntos aislados de la Figura 1). Un límite sobre cada hora daría alarma con esas horas, mientras que un daño real se mantiene en el tiempo.

**Decisión:** el indicador es $D^2$, suavizado en el tiempo para que una hora aislada no dé alarma.

### 7.3 Suavizado en el tiempo (EWMA)

**Qué se hace:** se calcula un **promedio móvil exponencial** (EWMA, *exponentially weighted moving average*) de $D^2$, medición por medición en orden de tiempo:

$$
Z_i = \lambda \, D_i^2 + (1 - \lambda) \, Z_{i-1}
\tag{11}
$$

donde $D_i^2$ es la distancia de Mahalanobis de la medición $i$ (Ec. 10), $Z_{i-1}$ el indicador de la medición anterior y $\lambda$ (entre 0 y 1) el peso de la actual; $Z_1 = D_1^2$.

- La medición de hace $k$ horas pesa $\lambda (1 - \lambda)^k$. Con $\lambda$ grande, $Z$ reacciona rápido pero tiene más ruido; con $\lambda$ pequeño, una hora mala casi no lo mueve, pero responde más lento. Con $\lambda = 1$, $Z = D^2$.
- $\lambda$ es un hiperparámetro (sección 7.5). Se prueban $\lambda$ = 1, 0.3, 0.1 y 0.05.

**Tabla 16.** Ejemplo ilustrativo del cálculo de $Z$ (Ec. 11) con $\lambda = 0.1$ (valores inventados, no del puente).

| Hora | $D^2$ | Cálculo | $Z$ |
|---|---|---|---|
| 1 | 1.0 | primera medición | 1.00 |
| 2 | 1.5 | 0.1 × 1.5 + 0.9 × 1.00 | 1.05 |
| 3 | 136 (hora mala) | 0.1 × 136 + 0.9 × 1.05 | 14.5 |
| 4 | 1.2 | 0.1 × 1.2 + 0.9 × 14.5 | 13.2 |
| 5 | 20 (empieza un cambio sostenido) | 0.1 × 20 + 0.9 × 13.2 | 13.9 |
| 6 | 20 | 0.1 × 20 + 0.9 × 13.9 | 14.5 |

Una hora mala sube $Z$ de golpe y después baja poco a poco; un cambio sostenido lo lleva a su nivel y lo mantiene.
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


# Smoothed indicator of the training measurements (already in time order) for each lambda
LAMBDAS = [1, 0.3, 0.1, 0.05]
for smoothing in LAMBDAS:
    training[f"Z_{smoothing}"] = ewma(training["D2"], smoothing)
''')

md(r"""
### 7.4 Límite de alarma

**Qué se hace:** el límite $Z_\text{lím}$ es el percentil $p$ de los valores de $Z$ del entrenamiento: se ordenan de menor a mayor y se toma el que está en la posición

$$
k = \frac{p}{100} \, (n - 1)
\tag{12}
$$

contando desde 0 e interpolando si $k$ no es entero (`np.percentile(Z, p)`), donde $n$ es el número de valores. Cada medición con $Z > Z_\text{lím}$ es una **alarma**. Con el puente sano, $Z$ supera el límite en el $(100 - p)$ % de las horas. No se usa un límite teórico (chi-cuadrado) porque los residuos no son normales (Figura 13).

### 7.5 Elección de $\lambda$ y del percentil

**Qué se hace:** el objetivo es detectar el daño temprano con pocas falsas alarmas. Se comparan combinaciones de $\lambda$ y $p$ con el entrenamiento (246 días) y dos medidas (Tabla 17):

- **Episodios de falsa alarma:** alarmas separadas por menos de 24 h cuentan como un episodio (una inspección).
- **Horas para detectar un cambio de referencia:** $D^2$ pasa de la mediana del entrenamiento a su percentil 99 y se queda ahí. Es un cambio inventado, sin datos del daño.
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
healthy_level = training["D2"].median()
reference_level = np.percentile(training["D2"], 99)
print(f"Typical healthy D2 (median): {healthy_level:.2f}; reference level (99th percentile): {reference_level:.1f}")

# 3. Limit (Eq. 12), training episodes and detection hours of each combination
PERCENTILES = [90, 95, 97.5, 99]
rows = []
for smoothing in LAMBDAS:
    for percentile in PERCENTILES:
        z_training = training[f"Z_{smoothing}"]
        limit = np.percentile(z_training, percentile)
        episodes = count_episodes(z_training > limit, training["start"])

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
''')

code_hidden(r'''
show_table(pd.DataFrame(rows), 17, "Límite de alarma (Ec. 12), episodios de falsa alarma en el entrenamiento y horas "
           "para detectar el cambio sostenido de referencia, para cada combinación de λ (Ec. 11) y percentil.",
           decimals=1)
''')

md(r"""
**Qué se encontró** (Tabla 17): sin suavizar ($\lambda = 1$) hay de 24 a 56 episodios en 246 días (de 3 a 7 al mes). Suavizar los reduce mucho y casi no retrasa la detección: con $\lambda = 0.1$ y $p = 95$ hay 9 episodios (uno al mes) y el cambio de referencia se detecta en 3 horas. Con más suavizado o un percentil más alto hay algo menos de episodios, pero la detección tarda más.

**Decisión:** $\lambda = 0.1$ y límite en el **percentil 95** del entrenamiento: un episodio de falsa alarma al mes se considera aceptable, y es la combinación que detecta más rápido entre las que lo cumplen (Figura 14).
""")

code(r'''
# Chosen smoothing and limit
LAMBDA = 0.1
PERCENTILE = 95
training["Z"] = training[f"Z_{LAMBDA}"]
Z_LIMIT = np.percentile(training["Z"], PERCENTILE)
print(f"Limit: Z_lim = {Z_LIMIT:.2f} (percentile {PERCENTILE} of {len(training)} training values)")
''')

code_hidden(r'''
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# (a) Histogram of Z in the training, linear axis (bins of equal width)
# (b) The same histogram with a logarithmic horizontal axis (bins of equal width in logarithmic scale)
linear_bins = np.linspace(0, training["Z"].max(), 60)
log_bins = np.logspace(np.log10(training["Z"].min()), np.log10(training["Z"].max()), 60)
for i, bins in [(0, linear_bins), (1, log_bins)]:
    axes[i].hist(training["Z"], bins=bins, color="tab:blue", alpha=0.7)
    axes[i].axvline(Z_LIMIT, color="tab:red", linestyle="--", label=f"Límite $Z_{{lím}}$ = {Z_LIMIT:.1f}")
    axes[i].set_ylabel("Mediciones")
    axes[i].text(Z_LIMIT * 1.1, axes[i].get_ylim()[1] * 0.8, f"{100 - PERCENTILE} %\nalarmas", color="tab:red")
    axes[i].text(Z_LIMIT * 0.9, axes[i].get_ylim()[1] * 0.8, f"{PERCENTILE} %\nnormales", ha="right")
    axes[i].legend(fontsize=8, loc="upper right")
axes[0].set_xlabel("$Z$ (Ec. 11)")
axes[1].set_xscale("log")
axes[1].set_xlabel("$Z$ (Ec. 11, escala logarítmica)")

# (c) Z in time, with the alarms in red
alarm = training["Z"] > Z_LIMIT
axes[2].plot(training.loc[~alarm, "start"], training.loc[~alarm, "Z"], ".", markersize=2,
             color="tab:blue", label="Normal")
axes[2].plot(training.loc[alarm, "start"], training.loc[alarm, "Z"], ".", markersize=2,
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
show_figure(fig, 14, "Indicador suavizado $Z$ (Ec. 11, λ = 0.1) del entrenamiento: histograma con eje horizontal "
            "(a) lineal y (b) logarítmico, con el límite en el percentil 95 (Ec. 12), y (c) en el tiempo, con las "
            "mediciones sobre el límite en rojo.")
''')

md(r"""
**Qué se encontró** (Figura 14): casi todos los valores de $Z$ del puente sano están entre 1 y 5, con una cola larga a la derecha; el límite deja fuera esa cola. Las alarmas del entrenamiento se agrupan en pocos episodios, todos de invierno: el inicio del monitoreo (10-11-1997, cuando $Z$ empieza con el $D^2$ de la primera medición), diciembre y febrero.

### 7.6 Resumen del algoritmo

Para cada medición nueva, en orden de tiempo:

1. Calcular $T_\text{pav}$ y sus medias de las últimas 6, 12, 24, 48, 72 y 168 h (Ec. 4).
2. Predecir $f_1$, $f_2$ y $f_3$ con los modelos de la Tabla 14 y calcular los tres residuos (Ec. 1).
3. Calcular $D^2$ con la media y la covarianza de los residuos del entrenamiento (Ec. 10).
4. Actualizar $Z$ con $\lambda = 0.1$ (Ec. 11).
5. Dar **alarma** si $Z > Z_\text{lím}$, el percentil 95 de $Z$ en el entrenamiento (Ec. 12).
""")

# ---------------------------------------------------------------- 8
md(r"""
---
<a id="sec8"></a>
## 8. Evaluación con los conjuntos de prueba

El sistema queda fijo: modelos de la Tabla 14 y algoritmo de la sección 7.6. Se evalúa una sola vez con los tres bloques de prueba.

### 8.1 Residuos

**Qué se hace:** cada modelo de la Tabla 14 se ajusta con todo el entrenamiento y predice las mediciones válidas de los bloques de prueba. Se comparan con los residuos fuera del fold del entrenamiento (Tabla 18, Figura 15).
""")

code(r'''
# 1. Variables of the linear model (Eq. 5) for all the measurements
data["T_pav_below_zero"] = np.minimum(data["T_pav"], 0)
for w in WINDOWS:
    data[f"T_pav_mean_{w}h_below_zero"] = np.minimum(data[f"T_pav_mean_{w}h"], 0)

# 2. Measurements to predict: the valid ones of the test blocks
test = data[data["valid"] & (data["block"] != "Entrenamiento")].copy()

# 3. f1: neural network with two layers of 30 and alpha = 0.01 (Table 14)
scaler = StandardScaler()
x_training = scaler.fit_transform(training[FLEXIBLE_FEATURES])
f1_mean = training["f1"].mean()
f1_std = training["f1"].std()
network = MLPRegressor(hidden_layer_sizes=(30, 30), alpha=0.01, early_stopping=True, max_iter=2000,
                       random_state=SEED)
network.fit(x_training, (training["f1"] - f1_mean) / f1_std)
test["predicted_f1"] = network.predict(scaler.transform(test[FLEXIBLE_FEATURES])) * f1_std + f1_mean

# 4. f2: linear regression with the one-week window (Table 14)
F2_FEATURES = linear_features("T_pav", [168])
linear_model = LinearRegression()
linear_model.fit(training[F2_FEATURES], training["f2"])
test["predicted_f2"] = linear_model.predict(test[F2_FEATURES])

# 5. f3: random forest with leaves of at least 20 and 7 variables per split (Table 14)
forest = RandomForestRegressor(n_estimators=200, min_samples_leaf=20, max_features=7, random_state=SEED, n_jobs=-1)
forest.fit(training[FLEXIBLE_FEATURES], training["f3"])
test["predicted_f3"] = forest.predict(test[FLEXIBLE_FEATURES])

# 6. Test residuals (Eq. 1)
for mode in MODES:
    test[f"residual_f{mode}"] = test[f"f{mode}"] - test[f"predicted_f{mode}"]

# 7. One table with the residuals of all the blocks (training out of the fold, section 7.1), in time order
columns = ["start", "block", "T_pav", "residual_f1", "residual_f2", "residual_f3"]
residuals_all = pd.concat([training[columns], test[columns]]).sort_values("start")
''')

code_hidden(r'''
# Mean and standard deviation of the residual of each mode in each block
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
show_table(pd.DataFrame(rows), 18, "Media y desviación estándar del residuo (Ec. 1) de cada modo en cada bloque. "
           "Entrenamiento: residuos fuera del fold; bloques de prueba: modelos ajustados con todo el entrenamiento.",
           decimals=4)
''')

code_hidden(r'''
# Residuals in time: left column the whole monitoring, right column from 01-07-1998 on
#    (start of the period, column of the figure)
PERIODS = [(data["start"].min(), 0), (pd.Timestamp("1998-07-01"), 1)]

fig, axes = plt.subplots(3, 2, figsize=(14, 8), sharey="row")
for period_start, col in PERIODS:
    period_rows = residuals_all[residuals_all["start"] >= period_start]
    for i in range(3):
        mode = MODES[i]
        ax = axes[i][col]
        for block in BLOCK_USE:
            block_rows = period_rows[period_rows["block"] == block]
            if len(block_rows) > 0:
                ax.plot(block_rows["start"], block_rows[f"residual_f{mode}"], ".", markersize=2,
                        color=COLORS[block], label=block)
        ax.axhline(0, color="black", linewidth=1)
        ax.axvline(DAMAGE_START, color="tab:red", linestyle="--")
        ax.set_ylabel(f"Residuo de $f_{mode}$ (Hz)")
        ax.set_title(labels[2 * i + col], loc="left")
        ax.tick_params(axis="x", labelrotation=30)
        ax.grid(alpha=0.3)
axes[0][0].legend(markerscale=6, fontsize=7, loc="upper left")

fig.tight_layout()
show_figure(fig, 15, "Residuos (Ec. 1) de los modelos elegidos (Tabla 14), por bloque: a la izquierda del 10-11-1997 "
            "al 10-09-1998 ((a) $f_1$, (c) $f_2$, (e) $f_3$) y a la derecha desde el 01-07-1998 ((b) $f_1$, "
            "(d) $f_2$, (f) $f_3$). La línea discontinua roja marca el primer descenso de la pila (11-08-1998, 13:15).")
''')

md(r"""
**Qué se encontró:**

- **Puente sano, invierno:** residuos como los del entrenamiento; medias de 0.007 a 0.023 Hz (Tabla 18, Figura 15a, c y e).
- **Puente sano, verano** (Figura 15b, d y f): dispersión igual o menor que en el entrenamiento, pero $f_2$ queda desplazado hacia abajo (media −0.063 Hz, una desviación estándar), de causa no identificada. El 15-07-1998 y el 16-07-1998 hay unas horas seguidas con residuos muy negativos en $f_1$ (hasta −0.33 Hz) y $f_3$ (hasta −0.47 Hz).
- **Puente con daño:** $f_2$ es el modo más sensible; baja por escalones hasta −0.5 Hz (media −0.410 Hz, unas 6.5 desviaciones estándar). $f_1$ y $f_3$ bajan unas 2 desviaciones estándar.
- En el entrenamiento hay episodios de varios días con residuos del mismo signo en los tres modos (diciembre, febrero), lo que explica su correlación (Tabla 15).

### 8.2 Falsas alarmas y retraso de la detección

**Qué se hace:** se aplica el algoritmo (sección 7.6) a todas las mediciones válidas en orden de tiempo, como en un monitoreo continuo. Se mide $D^2$ en cada bloque (Tabla 19, Figura 16), las falsas alarmas del puente sano (Tabla 20) y el **retraso** de la primera alarma desde el primer descenso de la pila (Tabla 21, Figura 17).
""")

code(r'''
# 1. Algorithm (section 7.6) on all the measurements in time order
residuals_all["D2"] = mahalanobis_squared(residuals_all)
residuals_all["Z"] = ewma(residuals_all["D2"], LAMBDA)
residuals_all["alarm"] = residuals_all["Z"] > Z_LIMIT

# 2. Healthy test blocks: measurements and episodes in alarm
rows = []
for block in ["Prueba, puente sano (invierno)", "Prueba, puente sano (verano)"]:
    block_rows = residuals_all[residuals_all["block"] == block]
    alarm_rows = block_rows[block_rows["alarm"]]
    alarm_days = sorted(set(alarm_rows["start"].dt.strftime("%d-%m-%Y")))
    rows.append({
        "Bloque": block,
        "Mediciones": len(block_rows),
        "En alarma": len(alarm_rows),
        "% en alarma": len(alarm_rows) / len(block_rows) * 100,
        "Episodios de falsa alarma": count_episodes(block_rows["alarm"], block_rows["start"]),
        "Días con alarma": ", ".join(alarm_days),
    })
false_alarm_table = pd.DataFrame(rows)

# 3. Damage block: first alarm, delay and share of measurements in alarm
damage_rows = residuals_all[residuals_all["block"] == "Prueba, con daño"]
first_alarm = damage_rows[damage_rows["alarm"]]["start"].min()
delay_hours = (first_alarm - DAMAGE_START).total_seconds() / 3600
measurements_before = (damage_rows["start"] < first_alarm).sum()
after_first = damage_rows[damage_rows["start"] >= first_alarm]
share_all = damage_rows["alarm"].mean() * 100
share_after = after_first["alarm"].mean() * 100
''')

code_hidden(r'''
# Summary of D2 in each block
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
show_table(pd.DataFrame(rows), 19, "Distancia de Mahalanobis al cuadrado (Ec. 10) en cada bloque.", decimals=2)
''')

code_hidden(r'''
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
            "monitoreo y (b) desde el 01-07-1998. La línea discontinua roja marca el primer descenso de la pila.")
''')

code_hidden(r'''
show_table(false_alarm_table, 20, "Falsas alarmas en los bloques de prueba del puente sano. Un episodio agrupa "
           "alarmas separadas por menos de 24 h.", decimals=1)

damage_table = pd.DataFrame([{
    "Inicio del daño": f"{DAMAGE_START:%d-%m-%Y %H:%M}",
    "Primera alarma": f"{first_alarm:%d-%m-%Y %H:%M}",
    "Retraso (h)": delay_hours,
    "Mediciones antes de la alarma": measurements_before,
    "% en alarma (todo el bloque)": share_all,
    "% en alarma (desde la primera)": share_after,
}])
show_table(damage_table, 21, "Detección del daño: primera alarma, retraso desde el primer descenso de la pila y "
           "porcentaje de mediciones en alarma.", decimals=1)
''')

code_hidden(r'''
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
show_figure(fig, 17, "Indicador suavizado $Z$ (Ec. 11) por bloque y límite de alarma (Ec. 12): (a) todo el monitoreo "
            "y (b) desde el 01-07-1998. La línea punteada roja marca el primer descenso de la pila.")
''')

md(r"""
**Qué se encontró:**

- **$D^2$** (Tabla 19, Figura 16): el invierno de prueba se parece al entrenamiento (mediana 1.16). En el verano sano la mediana sube a 1.93, por el desplazamiento de $f_2$, y las horas del 15-07-1998 y del 16-07-1998 llegan a 136. Con daño, la mediana es 49, unas 40 veces la del entrenamiento, aunque en los primeros días $D^2$ está entre 10 y 30.
- **Invierno sano:** 4 mediciones en alarma (1.2 %), en un episodio el 17-12-1997 (Tabla 20).
- **Verano sano:** 40 mediciones en alarma (12.3 %), en un solo episodio del 15-07-1998 al 17-07-1998: el error de identificación de unas 8 horas del 15-07-1998 sube $Z$ hasta unos 45, y tarda unos dos días en volver bajo el límite (Figura 17b).
- **Con daño:** primera alarma el 12-08-1998 a las 08:00, **18.8 h** después del primer descenso, en la séptima medición con daño (entre las 14:00 del 11-08-1998 y las 02:00 del 12-08-1998 no hay mediciones). Desde ahí, el 100 % de las mediciones con daño quedan en alarma (Tabla 21).

### 8.3 Separación entre puente sano y dañado (curva ROC)

**Qué se hace:** para evaluar el indicador con cualquier límite, se usa la **curva ROC** (*receiver operating characteristic*): para cada límite, la fracción de mediciones con daño en alarma (**tasa de detección**) frente a la de mediciones sanas de prueba en alarma (**tasa de falsas alarmas**). Su **área bajo la curva** es

$$
\text{AUC} = P\left(Z_\text{daño} > Z_\text{sano}\right)
\tag{13}
$$

donde $Z_\text{daño}$ y $Z_\text{sano}$ son los indicadores de una medición con daño y una sana de prueba tomadas al azar: vale 1 si separa perfectamente y 0.5 si no separa nada. Se calcula para $Z$ y para $D^2$ sin suavizar (Figura 18).
""")

code(r'''
# 1. Test measurements: 0 = healthy (winter and summer), 1 = damaged
test_rows = residuals_all[residuals_all["block"] != "Entrenamiento"]
is_damaged = (test_rows["block"] == "Prueba, con daño").astype(int)

# 2. ROC curve and AUC (Eq. 13) of each indicator
roc_results = {}
for column in ["Z", "D2"]:
    false_alarm_rate, detection_rate, limits = roc_curve(is_damaged, test_rows[column])
    auc = roc_auc_score(is_damaged, test_rows[column])
    roc_results[column] = (false_alarm_rate, detection_rate, auc)
    print(f"{column}: AUC = {auc:.3f}")

# 3. Point of the chosen limit
healthy_test = test_rows[is_damaged == 0]
damaged_test = test_rows[is_damaged == 1]
chosen_false_alarm_rate = (healthy_test["Z"] > Z_LIMIT).mean()
chosen_detection_rate = (damaged_test["Z"] > Z_LIMIT).mean()
''')

code_hidden(r'''
fig, ax = plt.subplots(figsize=(6, 5))
for column, indicator_label in [("Z", "$Z$ (suavizado, λ = 0.1)"), ("D2", "$D^2$ (sin suavizar)")]:
    false_alarm_rate, detection_rate, auc = roc_results[column]
    ax.plot(false_alarm_rate, detection_rate, label=f"{indicator_label}, AUC = {auc:.3f}")
ax.plot(chosen_false_alarm_rate, chosen_detection_rate, "o", color="black",
        label=f"Límite elegido ($Z_{{lím}}$ = {Z_LIMIT:.1f})")
ax.plot([0, 1], [0, 1], color="gray", linestyle=":")
ax.set_xlabel("Tasa de falsas alarmas (mediciones sanas de prueba)")
ax.set_ylabel("Tasa de detección (mediciones con daño)")
ax.legend(fontsize=8, loc="lower right")
ax.grid(alpha=0.3)

fig.tight_layout()
show_figure(fig, 18, "Curva ROC de los bloques de prueba con $Z$ (Ec. 11) y con $D^2$ (Ec. 10), su área bajo la "
            "curva (Ec. 13) y el punto del límite elegido.")
''')

md(r"""
**Qué se encontró** (Figura 18):

- El indicador separa casi perfectamente al puente sano del dañado: AUC = 0.992 con $Z$ y 0.988 con $D^2$.
- El límite elegido detecta el 98.8 % de las mediciones con daño, con el 6.8 % de las sanas de prueba en alarma (44 de 644, casi todas del episodio del 15-07-1998 al 17-07-1998).
- Las falsas alarmas que quedan vienen de un error de identificación, no de la temperatura.
""")

nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                  "language_info": {"name": "python"}}
nbf.write(nb, OUT)
print("written", len(cells), "cells")
