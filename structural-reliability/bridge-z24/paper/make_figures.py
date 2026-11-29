# Figures and tables of the paper z24_early_damage_detection.tex
# Run from the paper folder:  python make_figures.py
# Uses the same data and criteria as machine-learning-project/z24_step_by_step.ipynb

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Input files (in the parent folder, bridge-z24)
FREQUENCIES_FILE = "../results/ems_natural_frequencies.csv"
ENVIRONMENT_FILE = "../cache/ems_inventory.csv"

# Output folder for the figures
FIGURES_FOLDER = "figures"
os.makedirs(FIGURES_FOLDER, exist_ok=True)

# Important dates
PREP_START = pd.Timestamp("1998-08-05")           # start of the installation of the pier lowering system

# Temperature sensors
PAVEMENT_SENSORS = ["TP1", "TP2"]
SLAB_SENSORS = ["TDT2", "TDT3", "TDS1", "TDS2"]

# Font sizes for a figure printed at the full page width
plt.rcParams["font.size"] = 8


# ---------------------------------------------------------------
# 1. Data: frequencies and temperatures of the healthy bridge
# ---------------------------------------------------------------
frequencies = pd.read_csv(FREQUENCIES_FILE, parse_dates=["start"])
temperatures = pd.read_csv(ENVIRONMENT_FILE, usecols=["code"] + PAVEMENT_SENSORS + SLAB_SENSORS)

# Error codes of the data logger (for example 3276.7) are replaced by NaN
for column in PAVEMENT_SENSORS + SLAB_SENSORS:
    temperatures.loc[temperatures[column].abs() >= 100, column] = np.nan

# Pavement temperature (T) and slab temperature (T_slab)
temperatures["T"] = temperatures[PAVEMENT_SENSORS].mean(axis=1)
temperatures["T_slab"] = temperatures[SLAB_SENSORS].mean(axis=1)

# One table with both, in time order
data = pd.merge(frequencies, temperatures[["code", "T", "T_slab"]], on="code", how="left")
data = data.sort_values("start").reset_index(drop=True)

# Healthy bridge: measurements before the damage preparation
healthy = data[data["start"] < PREP_START]
print(f"Healthy measurements: {len(healthy)}, "
      f"from {healthy['start'].min():%d.%m.%Y} to {healthy['start'].max():%d.%m.%Y}")


# ---------------------------------------------------------------
# 2. Figure: frequency of each mode vs pavement temperature
# ---------------------------------------------------------------
# One column wide: the three modes one below the other, sharing the temperature axis
fig, axes = plt.subplots(3, 1, figsize=(3.35, 5.0), sharex=True)

columns = ["f1", "f2", "f3"]
labels = ["(a)", "(b)", "(c)"]
for k in range(3):
    ax = axes[k]
    ax.plot(healthy["T"], healthy[columns[k]], ".", markersize=1.5, alpha=0.4)
    ax.axvline(0, color="gray", linestyle="--", linewidth=0.8)     # 0 °C
    ax.set_ylabel(f"$f_{k + 1}$ (Hz)")
    ax.set_title(labels[k], loc="left")
    ax.grid(alpha=0.3)

# Only the bottom panel shows the temperature label
axes[2].set_xlabel("Pavement temperature (°C)")

fig.tight_layout()
fig.savefig(os.path.join(FIGURES_FOLDER, "frequency_vs_temperature.pdf"))
plt.close(fig)


# ---------------------------------------------------------------
# 3. Table: temperature range in each season (healthy bridge)
# ---------------------------------------------------------------
# Meteorological seasons: winter = Dec-Feb, spring = Mar-May, summer = Jun-Aug, autumn = Sep-Nov
def season_of(date):
    month = date.month
    if month in [12, 1, 2]:
        return "Winter"
    if month in [3, 4, 5]:
        return "Spring"
    if month in [6, 7, 8]:
        return "Summer"
    return "Autumn"


healthy = healthy.copy()
healthy["season"] = healthy["start"].apply(season_of)

rows = []
for season in ["Autumn", "Winter", "Spring", "Summer"]:
    part = healthy[healthy["season"] == season]
    below_zero = (part["T"] < 0).sum() / part["T"].notna().sum() * 100
    rows.append({
        "season": season,
        "from": f"{part['start'].min():%d.%m.%Y}",
        "to": f"{part['start'].max():%d.%m.%Y}",
        "n": len(part),
        "T_min": part["T"].min(),
        "T_mean": part["T"].mean(),
        "T_max": part["T"].max(),
        "Tslab_min": part["T_slab"].min(),
        "Tslab_mean": part["T_slab"].mean(),
        "Tslab_max": part["T_slab"].max(),
        "below_zero_%": below_zero,
    })

# Whole healthy period
below_zero = (healthy["T"] < 0).sum() / healthy["T"].notna().sum() * 100
rows.append({
    "season": "All",
    "from": f"{healthy['start'].min():%d.%m.%Y}",
    "to": f"{healthy['start'].max():%d.%m.%Y}",
    "n": len(healthy),
    "T_min": healthy["T"].min(),
    "T_mean": healthy["T"].mean(),
    "T_max": healthy["T"].max(),
    "Tslab_min": healthy["T_slab"].min(),
    "Tslab_mean": healthy["T_slab"].mean(),
    "Tslab_max": healthy["T_slab"].max(),
    "below_zero_%": below_zero,
})

table = pd.DataFrame(rows)
pd.set_option("display.width", 200)
print(table.round(1).to_string(index=False))


# ---------------------------------------------------------------
# 4. Values quoted in the text: frequency change with temperature
# ---------------------------------------------------------------
for column in columns:
    near_zero = healthy[(healthy["T"] >= 0) & (healthy["T"] < 2)][column].median()
    warm = healthy[(healthy["T"] >= 28) & (healthy["T"] < 32)][column].median()
    cold = healthy[healthy["T"] < 0][column].quantile(0.99)
    print(f"{column}: median 0-2 °C = {near_zero:.2f} Hz, median 28-32 °C = {warm:.2f} Hz, "
          f"change = {(warm - near_zero) / near_zero * 100:.1f} %, "
          f"99th percentile below 0 °C = {cold:.2f} Hz ({(cold - near_zero) / near_zero * 100:.1f} %)")


# ---------------------------------------------------------------
# 5. Figure: sketch of the bridge and position of the sensors used in this study
# ---------------------------------------------------------------
# Schematic, not to scale. Positions are approximate, read from the drawings of the
# EMS documentation (Figs. 27 and 37 to 39 of datos/Z24-EMS-readme.pdf and datos/C11-Appendices.pdf).
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon, Rectangle

# Geometry (m): x = 0 at the Utzenstorf abutment and x = 58 at the Koppigen abutment
SUPPORTS = [0.0, 14.0, 44.0, 58.0]   # abutment, pier, pier, abutment
DECK_START = -2.7                    # the deck goes 2.70 m beyond each abutment
DECK_END = 60.7
HALF_WIDTH = 4.3                     # deck width = 8.60 m
DECK_DEPTH = 1.1
PIER_HEIGHT = 4.5
GROUND = -DECK_DEPTH - PIER_HEIGHT   # level of the valley floor in the elevation

# Cross-sections with temperature sensors: name -> approximate x position (m)
TEMPERATURE_SECTIONS = {"S1": 8.4, "S2": 29.0, "S3": 51.0}

# Deck accelerometers used in this study: channel -> (x, y, direction)
# y = 0 on the deck axis, y > 0 towards the north edge; "V" = vertical, "L" = longitudinal, "T" = transverse
DECK_ACCELEROMETERS = {
    "05": (6.3, 2.6, "V"),
    "06": (9.7, 0.0, "L"),
    "16": (14.0, 0.9, "T"),
    "07": (48.1, 2.6, "V"),
    "12": (52.3, 2.6, "V"),
    "14": (55.4, 0.9, "T"),
}

SENSOR_COLOR = "tab:red"
STRUCTURE_COLOR = "0.85"
EARTH_COLOR = "0.93"
plt.rcParams["font.size"] = 7


# Draws an out-of-plane accelerometer (circle with a dot)
def draw_out_of_plane(ax, x, y):
    ax.plot(x, y, "o", markersize=5, markerfacecolor="white", markeredgecolor=SENSOR_COLOR, markeredgewidth=0.9)
    ax.plot(x, y, "o", markersize=1.5, color=SENSOR_COLOR)


# Draws an in-plane accelerometer as a double arrow along its direction
def draw_in_plane(ax, x, y, dx, dy):
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x - dx, y - dy),
                arrowprops=dict(arrowstyle="<|-|>", color=SENSOR_COLOR, linewidth=0.9, mutation_scale=6))


fig, axes = plt.subplots(3, 1, figsize=(3.35, 4.9), gridspec_kw={"height_ratios": [1.15, 1.0, 1.3]})

# (a) Elevation: spans, piers and temperature cross-sections
ax = axes[0]

# Embankments behind the abutments and valley floor
left_embankment = [(DECK_START - 1.5, -DECK_DEPTH), (0.0, -DECK_DEPTH), (6.0, GROUND), (DECK_START - 1.5, GROUND)]
right_embankment = [(DECK_END + 1.5, -DECK_DEPTH), (58.0, -DECK_DEPTH), (52.0, GROUND), (DECK_END + 1.5, GROUND)]
ax.add_patch(Polygon(left_embankment, closed=True, facecolor=EARTH_COLOR, edgecolor="black", linewidth=0.4))
ax.add_patch(Polygon(right_embankment, closed=True, facecolor=EARTH_COLOR, edgecolor="black", linewidth=0.4))
ax.add_patch(Rectangle((DECK_START - 1.5, GROUND - 0.8), DECK_END - DECK_START + 3.0, 0.8,
                       facecolor=EARTH_COLOR, edgecolor="none"))
ax.plot([6.0, 52.0], [GROUND, GROUND], color="black", linewidth=0.4)

# Deck, piers and abutments
ax.add_patch(Rectangle((DECK_START, -DECK_DEPTH), DECK_END - DECK_START, DECK_DEPTH,
                       facecolor=STRUCTURE_COLOR, edgecolor="black", linewidth=0.6))
for x in SUPPORTS:
    ax.add_patch(Rectangle((x - 0.5, GROUND), 1.0, PIER_HEIGHT, facecolor="0.6", edgecolor="black", linewidth=0.4))

# Span lengths
for k in range(3):
    left = SUPPORTS[k]
    right = SUPPORTS[k + 1]
    ax.annotate("", xy=(left, 1.2), xytext=(right, 1.2),
                arrowprops=dict(arrowstyle="<->", linewidth=0.5, mutation_scale=5))
    ax.text((left + right) / 2, 1.5, f"{right - left:.0f} m", ha="center", va="bottom")

# Temperature cross-sections
for name, x in TEMPERATURE_SECTIONS.items():
    ax.plot([x, x], [0.5, -DECK_DEPTH - 0.5], color=SENSOR_COLOR, linestyle="--", linewidth=0.8)
    ax.text(x, -DECK_DEPTH - 0.7, name, color=SENSOR_COLOR, ha="center", va="top")

ax.text(DECK_START - 1.5, 3.2, "Utzenstorf", ha="left", va="bottom")
ax.text(DECK_END + 1.5, 3.2, "Koppigen", ha="right", va="bottom")
ax.set_xlim(DECK_START - 1.5, DECK_END + 1.5)
ax.set_ylim(GROUND - 0.8, 4.4)
ax.set_title("(a) Elevation", loc="left")
ax.axis("off")

# (b) Plan view of the deck: accelerometers
ax = axes[1]
ax.add_patch(Rectangle((DECK_START, -HALF_WIDTH), DECK_END - DECK_START, 2 * HALF_WIDTH,
                       facecolor=STRUCTURE_COLOR, edgecolor="black", linewidth=0.6))
for x in SUPPORTS:
    ax.plot([x, x], [-HALF_WIDTH, HALF_WIDTH], color="black", linestyle=":", linewidth=0.6)

for channel, (x, y, direction) in DECK_ACCELEROMETERS.items():
    if direction == "V":
        draw_out_of_plane(ax, x, y)
        ax.text(x, HALF_WIDTH + 0.3, channel, ha="center", va="bottom", color=SENSOR_COLOR)
    elif direction == "L":
        draw_in_plane(ax, x, y, 3.0, 0.0)
        ax.text(x, y - 1.0, channel, ha="center", va="top", color=SENSOR_COLOR)
    else:
        draw_in_plane(ax, x, y, 0.0, 1.6)
        ax.text(x + 1.0, y, channel, ha="left", va="center", color=SENSOR_COLOR)

ax.text(DECK_END + 0.8, HALF_WIDTH, "North", ha="left", va="top")
ax.text(DECK_END + 0.8, -HALF_WIDTH, "South", ha="left", va="bottom")
ax.set_xlim(DECK_START - 1.5, DECK_END + 7.5)
ax.set_ylim(-HALF_WIDTH - 0.8, HALF_WIDTH + 2.2)
ax.set_title("(b) Plan view of the deck", loc="left")
ax.axis("off")

# (c) Cross-section: box girder, temperature sensors and pier accelerometer
ax = axes[2]
outline = [(-4.3, 0.0), (4.3, 0.0), (4.3, -0.2), (3.0, -0.4), (3.0, -1.1),
           (-3.0, -1.1), (-3.0, -0.4), (-4.3, -0.2)]
ax.add_patch(Polygon(outline, closed=True, facecolor=STRUCTURE_COLOR, edgecolor="black", linewidth=0.6))
ax.add_patch(Rectangle((-2.65, -0.9), 2.5, 0.65, facecolor="white", edgecolor="black", linewidth=0.4))   # south cell
ax.add_patch(Rectangle((0.15, -0.9), 2.5, 0.65, facecolor="white", edgecolor="black", linewidth=0.4))    # north cell
ax.add_patch(Rectangle((-4.3, 0.0), 1.0, 0.25, facecolor="0.7", edgecolor="black", linewidth=0.4))      # south footway
ax.add_patch(Rectangle((3.3, 0.0), 1.0, 0.25, facecolor="0.7", edgecolor="black", linewidth=0.4))       # north footway
ax.add_patch(Rectangle((-3.3, 0.0), 6.6, 0.08, facecolor="0.3", edgecolor="none"))                     # pavement
ax.add_patch(Rectangle((-1.6, -3.0), 3.2, 1.9, facecolor="0.6", edgecolor="black", linewidth=0.4))      # pier

# Temperature sensors: pavement (TP) and upper slab (TDT on top, TDS below)
temperature_sensors = [(-0.3, 0.04), (0.45, -0.05), (0.45, -0.21)]
for (x, y) in temperature_sensors:
    ax.plot(x, y, "o", markersize=3.5, color=SENSOR_COLOR)
ax.annotate("TP (pavement)", xy=(-0.3, 0.04), xytext=(-2.6, 0.75), color=SENSOR_COLOR, ha="center",
            arrowprops=dict(arrowstyle="-", color=SENSOR_COLOR, linewidth=0.5))
ax.annotate("TDT, TDS (upper slab)", xy=(0.45, -0.05), xytext=(2.2, 0.75), color=SENSOR_COLOR, ha="center",
            arrowprops=dict(arrowstyle="-", color=SENSOR_COLOR, linewidth=0.5))

# Pier accelerometer 03 (longitudinal, out of the drawing plane)
draw_out_of_plane(ax, 1.75, -1.6)
ax.text(2.1, -1.6, "03", ha="left", va="center", color=SENSOR_COLOR)

ax.text(-4.3, -2.2, "South", ha="left", va="center")
ax.text(4.3, -2.2, "North", ha="right", va="center")
ax.set_xlim(-4.8, 4.8)
ax.set_ylim(-3.1, 1.1)
ax.set_aspect("equal")
ax.set_title("(c) Cross-section", loc="left")
ax.axis("off")

# Legend for the three panels
handles = [
    Line2D([], [], marker=r"$\odot$", linestyle="none", markersize=7, color=SENSOR_COLOR,
           label="Accelerometer, out of plane"),
    Line2D([], [], marker=r"$\leftrightarrow$", linestyle="none", markersize=8, color=SENSOR_COLOR,
           label="Accelerometer, in plane"),
    Line2D([], [], marker="o", linestyle="none", markersize=3.5, color=SENSOR_COLOR, label="Temperature sensor"),
    Line2D([], [], color=SENSOR_COLOR, linestyle="--", linewidth=0.8, label="Temperature cross-section"),
]
fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, handletextpad=0.4,
           columnspacing=1.0, handlelength=1.5)

fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig(os.path.join(FIGURES_FOLDER, "bridge_sensors.pdf"))
plt.close(fig)


# ---------------------------------------------------------------
# 6. Figure: frequencies of the three modes during the damage preparation
# ---------------------------------------------------------------
# From 05.08.1998 to the first pier lowering (11.08.1998, 13:15) the system to lower the pier was installed.
# Top row: each mode vs temperature, preparation over the healthy cloud (f2 drops below it).
# Bottom row: each mode in time, from 15.07.1998 (f1 and f3 rise for about a day on 06-07.08).
import matplotlib.dates as mdates

DAMAGE_START = pd.Timestamp("1998-08-11 13:15")   # first pier lowering
WINDOW_START = pd.Timestamp("1998-07-15")         # three weeks before the preparation

preparation = data[(data["start"] >= PREP_START) & (data["start"] < DAMAGE_START)]
before = data[(data["start"] >= WINDOW_START) & (data["start"] < PREP_START)]
print(f"Preparation measurements: {len(preparation)}")

# Values quoted in the text: median frequency between 20 and 35 °C, healthy bridge vs preparation
healthy_warm = healthy[(healthy["T"] >= 20) & (healthy["T"] <= 35)]
preparation_warm = preparation[(preparation["T"] >= 20) & (preparation["T"] <= 35)]
for column in ["f1", "f2", "f3"]:
    healthy_median = healthy_warm[column].median()
    preparation_median = preparation_warm[column].median()
    change = (preparation_median - healthy_median) / healthy_median * 100
    print(f"{column} median between 20 and 35 °C: healthy {healthy_median:.3f} Hz, "
          f"preparation {preparation_median:.3f} Hz, change = {change:.1f} %")

with plt.rc_context({"font.size": 7}):
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 3.9))
    columns = ["f1", "f2", "f3"]
    labels = ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)"]

    for i in range(3):
        column = columns[i]

        # Top row: frequency vs pavement temperature
        ax = axes[0][i]
        ax.plot(healthy["T"], healthy[column], ".", markersize=1.5, alpha=0.4, color="tab:blue",
                label="Healthy (10.11.1997 to 04.08.1998)")
        ax.plot(preparation["T"], preparation[column], "^", markersize=2.5, color="tab:red",
                label="Damage preparation (05.08 to 11.08.1998)")
        ax.axvline(0, color="gray", linestyle="--", linewidth=0.8)     # 0 °C
        ax.set_xlabel("Pavement temperature (°C)")
        ax.set_ylabel(f"$f_{i + 1}$ (Hz)")
        ax.set_title(labels[i], loc="left")
        ax.grid(alpha=0.3)

        # Bottom row: frequency in time, from three weeks before the preparation
        ax = axes[1][i]
        ax.plot(before["start"], before[column], ".", markersize=1.5, alpha=0.6, color="tab:blue")
        ax.plot(preparation["start"], preparation[column], "^", markersize=2.5, color="tab:red")
        ax.xaxis.set_major_locator(mdates.DayLocator(bymonthday=[15, 25, 5]))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
        ax.set_xlabel("Date (1998)")
        ax.set_ylabel(f"$f_{i + 1}$ (Hz)")
        ax.set_title(labels[3 + i], loc="left")
        ax.grid(alpha=0.3)

    # One legend for the six panels
    handles, legend_labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, legend_labels, loc="upper center", ncol=2, frameon=False, markerscale=2.5)

    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(os.path.join(FIGURES_FOLDER, "damage_preparation.pdf"))
    plt.close(fig)


# ---------------------------------------------------------------
# 7. Figure: division of the data (weekly folds, tests and excluded period)
# ---------------------------------------------------------------
# Same blocks and folds as machine-learning-project/z24_step_by_step.ipynb (step 3)

WINTER_TEST_START = pd.Timestamp("1997-12-15")    # healthy test block in winter (two weeks)
WINTER_TEST_END = pd.Timestamp("1997-12-29")
TEST_START = pd.Timestamp("1998-07-15")           # start of the healthy test block in summer
N_FOLDS = 5

# 1. Valid measurements: the three frequencies and both temperatures (same criterion as the notebook)
complete = (data["f1"].notna() & data["f2"].notna() & data["f3"].notna()
            & data["T"].notna() & data["T_slab"].notna())

# 2. Time blocks
in_winter_test = (data["start"] >= WINTER_TEST_START) & (data["start"] < WINTER_TEST_END)
training = data[(data["start"] < TEST_START) & ~in_winter_test & complete].copy()
winter_test = data[in_winter_test & complete]
summer_test = data[(data["start"] >= TEST_START) & (data["start"] < PREP_START) & complete]
preparation_block = data[(data["start"] >= PREP_START) & (data["start"] < DAMAGE_START)]
damage_test = data[(data["start"] >= DAMAGE_START) & complete]

# 3. Folds: week counted from midnight of the first training day (Monday 10.11.1997),
#    weeks assigned in turn to the 5 folds
first_date = training["start"].min().normalize()
week = (training["start"] - first_date).dt.days // 7
training["fold"] = week % N_FOLDS + 1

# Values of the table of the paper
for fold in range(1, N_FOLDS + 1):
    fold_data = training[training["fold"] == fold]
    print(f"Fold {fold}: {len(fold_data)} measurements, {(fold_data['T'] < 0).sum()} below 0 °C")
print(f"Training and validation: {len(training)} measurements, {(training['T'] < 0).sum()} below 0 °C")
for name, block_data in [("Healthy test, winter", winter_test), ("Healthy test, summer", summer_test),
                         ("Damage preparation (excluded, all measurements)", preparation_block),
                         ("Damage test", damage_test)]:
    print(f"{name}: {len(block_data)} measurements, {(block_data['T'] < 0).sum()} below 0 °C")

# Points coloured by fold; background shaded by block
from matplotlib.patches import Patch

FOLD_COLORS = ["tab:blue", "tab:orange", "tab:purple", "tab:cyan", "tab:brown"]
TEST_POINTS_COLOR = "0.25"
DATA_END = data["start"].max()

fig, ax = plt.subplots(figsize=(3.35, 2.9))

# 1. Shaded background of each block (start, end, color, transparency, hatch, label)
#    The training block is split in two by the winter test
BLOCK_SHADES = [
    (first_date, WINTER_TEST_START, "tab:blue", 0.10, None, "Training and validation"),
    (WINTER_TEST_START, WINTER_TEST_END, "tab:green", 0.22, None, "Test, healthy"),
    (WINTER_TEST_END, TEST_START, "tab:blue", 0.10, None, "Training and validation"),
    (TEST_START, PREP_START, "tab:green", 0.22, None, "Test, healthy"),
    (PREP_START, DAMAGE_START, "0.5", 0.30, "////", "Preparation (excluded)"),
    (DAMAGE_START, DATA_END, "tab:red", 0.18, None, "Test, damaged"),
]
shade_handles = []
labels_in_legend = []
for start, end, color, alpha, hatch, label in BLOCK_SHADES:
    ax.axvspan(start, end, facecolor=color, alpha=alpha, hatch=hatch, edgecolor="0.4", linewidth=0)
    if label not in labels_in_legend:       # one legend entry per block type
        shade_handles.append(Patch(facecolor=color, alpha=alpha, hatch=hatch, edgecolor="0.4", label=label))
        labels_in_legend.append(label)

# 2. Training and validation: each fold with its own color
fold_handles = []
for fold in range(1, N_FOLDS + 1):
    fold_data = training[training["fold"] == fold]
    line, = ax.plot(fold_data["start"], fold_data["T"], ".", markersize=0.8, color=FOLD_COLORS[fold - 1],
                    label=f"Fold {fold}")
    fold_handles.append(line)

# 3. Test blocks and excluded period: one dark color, the shading tells them apart
for block_data in [winter_test, summer_test, preparation_block, damage_test]:
    ax.plot(block_data["start"], block_data["T"], ".", markersize=0.8, color=TEST_POINTS_COLOR)

ax.axhline(0, color="gray", linestyle="--", linewidth=0.6)
ax.set_ylabel("Pavement temperature (°C)")
ax.set_xlim(pd.Timestamp("1997-11-01"), DATA_END + pd.Timedelta(days=5))
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[11, 1, 3, 5, 7, 9]))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))

# Legend above the plot: folds in the first row, blocks in the second
fig.legend(handles=fold_handles, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=5, fontsize=6,
           markerscale=6, frameon=False, handletextpad=0.1, columnspacing=0.7)
fig.legend(handles=shade_handles, loc="upper center", bbox_to_anchor=(0.5, 0.945), ncol=2, fontsize=6,
           frameon=False, handlelength=1.5, handletextpad=0.4, columnspacing=0.8)

fig.tight_layout(rect=(0, 0, 1, 0.84))
fig.savefig(os.path.join(FIGURES_FOLDER, "data_split.pdf"))
plt.close(fig)


# ---------------------------------------------------------------
# 8. Figure: flowchart of the method
# ---------------------------------------------------------------
MODEL_COLOR = "#dbe9f6"        # boxes of the model trained with the healthy bridge
MEASURED_COLOR = "0.92"        # boxes of the measurements
ALARM_COLOR = "#f6d5d5"        # alarm box

fig, ax = plt.subplots(figsize=(3.35, 2.55))
ax.set_xlim(0, 10)
ax.set_ylim(0, 8.6)
ax.axis("off")


# Draws a box with text centred at (x, y) and returns it, so that arrows can be attached to it
def draw_box(x, y, text, color):
    return ax.text(x, y, text, ha="center", va="center", fontsize=6.5, linespacing=1.3,
                   bbox=dict(boxstyle="round,pad=0.45", facecolor=color, edgecolor="0.3", linewidth=0.6))


# Draws an arrow from a point of one box to a point of another (points as fractions of each box)
def draw_arrow(box_from, box_to, point_from=(0.5, 0.0), point_to=(0.5, 1.0)):
    ax.annotate("", xy=point_to, xycoords=box_to, xytext=point_from, textcoords=box_from,
                arrowprops=dict(arrowstyle="-|>", color="0.2", linewidth=0.7, mutation_scale=7,
                                shrinkA=4, shrinkB=4))


# 1. Measured frequencies of the continuous monitoring (left) and frequencies predicted by the ML model (right)
measured = draw_box(2.5, 7.7, "Monitored frequencies\n$f_1, f_2, f_3$", MEASURED_COLOR)
predicted = draw_box(7.5, 7.7, "ML predicted frequencies\n$\\hat{f}_1, \\hat{f}_2, \\hat{f}_3$", MODEL_COLOR)

# 2. Comparison and alarm (centre)
residuals = draw_box(5.0, 5.9, "Residuals $r = f - \\hat{f}$", MEASURED_COLOR)
mahalanobis = draw_box(5.0, 4.3, "Mahalanobis distance\nof the three residuals", MEASURED_COLOR)
ewma = draw_box(5.0, 2.7, "EWMA (smoothing in time)", MEASURED_COLOR)
alarm = draw_box(5.0, 0.8, "Damage alarm if the\nEWMA exceeds the limit", ALARM_COLOR)
limit = draw_box(8.65, 0.8, "Limit from the\nhealthy bridge\n(normal scatter)", MODEL_COLOR)

draw_arrow(measured, residuals, point_to=(0.3, 1.0))
draw_arrow(predicted, residuals, point_to=(0.7, 1.0))
draw_arrow(residuals, mahalanobis)
draw_arrow(mahalanobis, ewma)
draw_arrow(ewma, alarm)
draw_arrow(limit, alarm, point_from=(0.0, 0.5), point_to=(1.0, 0.5))

fig.tight_layout(pad=0.2)
fig.savefig(os.path.join(FIGURES_FOLDER, "method_flowchart.pdf"))
plt.close(fig)
