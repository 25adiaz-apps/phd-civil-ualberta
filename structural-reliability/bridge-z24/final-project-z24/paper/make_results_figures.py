# Figures of the Results section of the paper z24_early_damage_detection.tex
# Run from the paper folder:  python make_results_figures.py
# Does not calculate anything: it only reads the files that notebook/z24_damage_detection.ipynb saves in
# ../results/ (section 10 of the notebook) and draws the figures. Run the notebook first.

import json
import os

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

# Results of the notebook
RESULTS_FOLDER = "../results"

# Output folder for the figures
FIGURES_FOLDER = "figures"
os.makedirs(FIGURES_FOLDER, exist_ok=True)

# Important dates (only to shade the blocks and set the axes)
WINTER_TEST_START = pd.Timestamp("1997-12-15")    # healthy test block in winter (two weeks)
WINTER_TEST_END = pd.Timestamp("1997-12-29")      # day after the last day
TEST_START = pd.Timestamp("1998-07-15")           # healthy test block in summer
PREP_START = pd.Timestamp("1998-08-05")           # start of the installation of the pier lowering system
DAMAGE_START = pd.Timestamp("1998-08-11 13:15")   # first pier lowering

MODES = [1, 2, 3]
WINDOWS = [6, 12, 24, 48, 72, 168]
PANEL_LABELS = ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)"]

# Widths of the figures: one column and the full page
COLUMN_WIDTH = 3.35
PAGE_WIDTH = 7.0
plt.rcParams["font.size"] = 7
plt.rcParams["axes.titlesize"] = 7

# Names of the blocks in the notebook
TRAINING = "Entrenamiento"

# ---------------------------------------------------------------
# 1. Files of the notebook
# ---------------------------------------------------------------
training = pd.read_csv(os.path.join(RESULTS_FOLDER, "training_measurements.csv"), parse_dates=["start"])
residuals_all = pd.read_csv(os.path.join(RESULTS_FOLDER, "all_blocks_detection.csv"), parse_dates=["start"])
linear_table = pd.read_csv(os.path.join(RESULTS_FOLDER, "linear_history_rmse.csv"))
binned = pd.read_csv(os.path.join(RESULTS_FOLDER, "binned_residuals.csv"))
binned_models = pd.read_csv(os.path.join(RESULTS_FOLDER, "binned_residuals_models.csv"))
mlp_grid = pd.read_csv(os.path.join(RESULTS_FOLDER, "mlp_grid_rmse.csv"))
candidates = pd.read_csv(os.path.join(RESULTS_FOLDER, "one_se_candidates.csv"))
trade_off = pd.read_csv(os.path.join(RESULTS_FOLDER, "smoothing_limit_trade_off.csv"))
roc = pd.read_csv(os.path.join(RESULTS_FOLDER, "roc_curves.csv"))
with open(os.path.join(RESULTS_FOLDER, "key_numbers.json"), encoding="utf-8") as file:
    key_numbers = json.load(file)
Z_LIMIT = key_numbers["Z_limit"]["value"]


# Mean residual of each temperature bin, as saved by the notebook
def bins_of(model, mode):
    rows = binned[(binned["model"] == model) & (binned["mode"] == mode)]
    return rows["T_pav"], rows["mean_residual"]


# ---------------------------------------------------------------
# 2. Figure: residuals of each model against the pavement temperature, in the order they were tried
# ---------------------------------------------------------------
# (name of the residual columns, label at the left of the row)
ROW_MODELS = [("pavement_2s", "Two slopes"),
              ("linear_history", "Linear with\nhistory"),
              ("linear_history_sqrt_I", "Linear with history\n" + r"and $\sqrt{I}$"),
              ("mlp", "Best neural\nnetwork")]
ROW_COLUMNS = {"pavement_2s": "pavement_2s", "linear_history": "linear_history",
               "linear_history_sqrt_I": "freezing", "mlp": "mlp"}
LETTERS = ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)", "(g)", "(h)", "(i)", "(j)", "(k)", "(l)"]
fig, axes = plt.subplots(4, 3, figsize=(PAGE_WIDTH, 6.6), sharex=True)
for i in range(3):
    mode = MODES[i]
    # Same vertical axis in the whole column: lowest and highest residual of the four models
    low = 0
    high = 0
    for name, label in ROW_MODELS:
        residuals = training[f"res_{ROW_COLUMNS[name]}_f{mode}"]
        low = min(low, residuals.min())
        high = max(high, residuals.max())
    margin = 0.05 * (high - low)
    for row in range(4):
        name, label = ROW_MODELS[row]
        column = ROW_COLUMNS[name]
        ax = axes[row, i]
        ax.plot(training["T_pav"], training[f"res_{column}_f{mode}"], ".", markersize=1.0, alpha=0.35,
                color="tab:blue")
        centers, means = bins_of(column, mode)
        ax.plot(centers, means, "-", color="black", linewidth=1.0, label="Mean of each 2 °C bin")
        ax.axhline(0, color="0.3", linewidth=0.6)
        ax.axvline(0, color="gray", linestyle="--", linewidth=0.6)
        ax.set_ylim(low - margin, high + margin)
        ax.set_ylabel(f"Residual of $f_{mode}$ (Hz)")
        ax.set_title(LETTERS[3 * row + i], loc="left")
        ax.grid(alpha=0.3)
    axes[3, i].set_xlabel("Pavement temperature, $T$ (°C)")
axes[0, 0].legend(fontsize=6, loc="lower right")
fig.align_ylabels(axes[:, 0])
fig.tight_layout(pad=0.3)
fig.subplots_adjust(left=0.12, wspace=0.42)
# Name of the model at the left of each row, at the height of the middle of the row
for row in range(4):
    position = axes[row, 0].get_position()
    fig.text(0.028, (position.y0 + position.y1) / 2, ROW_MODELS[row][1], rotation=90, ha="center", va="center",
             fontsize=7, fontweight="bold")
fig.savefig(os.path.join(FIGURES_FOLDER, "residuals_two_slope.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 3. Figure: RMSE of the linear regression with each window, pavement and slab
# ---------------------------------------------------------------
fig, axes = plt.subplots(3, 1, figsize=(COLUMN_WIDTH, 4.3), sharex=True)
for i in range(3):
    mode = MODES[i]
    ax = axes[i]
    for temperature, style, marker, label in [("Pavimento", "-", "o", "Pavement"), ("Losa", "--", "s", "Slab")]:
        # One value per option, in the order of the notebook: two slopes, each window, all the windows
        values = linear_table[linear_table["Temperatura"] == temperature][f"RMSE f{mode} (Hz)"].to_list()
        positions = list(range(len(values)))
        is_pavement = temperature == "Pavimento"
        ax.plot(positions, values, style, marker=marker, markersize=3.5, color="black" if is_pavement else "0.5",
                markerfacecolor="black" if is_pavement else "white", label=label)
    ax.set_ylabel(f"RMSE of $f_{mode}$ (Hz)")
    ax.set_title(PANEL_LABELS[i], loc="left")
    ax.grid(alpha=0.3)
axes[2].set_xticks(positions)
axes[2].set_xticklabels(["Two\nslopes"] + [f"+{w} h" for w in WINDOWS] + ["+all"])
axes[2].set_xlabel("History added to the two-slope model")
axes[0].legend(fontsize=6, loc="upper right")
fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(FIGURES_FOLDER, "linear_history_rmse.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 4. Figure: mean residual and RMSE in each 2 °C bin, for every model in the order they were tried
# ---------------------------------------------------------------
# (name of the model in the notebook, label, color, marker)
MODEL_STYLES = [("Dos pendientes", "Two slopes", "tab:gray", "^"),
                ("Lineal con historia", "Linear with history", "tab:blue", "o"),
                ("Lineal con historia y √I", r"Linear with history and $\sqrt{I}$", "tab:green", "D"),
                ("Mejor red neuronal", "Best neural network", "tab:orange", "s"),
                ("Red neuronal elegida", "Chosen neural network", "tab:red", "v")]
fig, axes = plt.subplots(2, 3, figsize=(PAGE_WIDTH, 3.8), sharex=True)
for i in range(3):
    mode = MODES[i]
    for name, label, color, marker in MODEL_STYLES:
        rows = binned_models[(binned_models["Modelo"] == name) & (binned_models["Modo"] == mode)]
        # Each bin is drawn at its center; the notebook left out the bins with fewer than 10 measurements
        centers = (rows["Desde (°C)"] + rows["Hasta (°C)"]) / 2
        axes[0, i].plot(centers, rows["Residuo medio (Hz)"], "-", marker=marker, markersize=2.2, linewidth=0.7,
                        color=color, label=label)
        axes[1, i].plot(centers, rows["RMSE (Hz)"], "-", marker=marker, markersize=2.2, linewidth=0.7,
                        color=color, label=label)
    for row in range(2):
        ax = axes[row, i]
        ax.axvline(0, color="black", linestyle="--", linewidth=0.6)
        ax.axvline(-3, color="black", linestyle=":", linewidth=0.8)
        ax.axvline(25, color="black", linestyle="-.", linewidth=0.6)
        ax.grid(alpha=0.3)
    axes[0, i].axhline(0, color="0.3", linewidth=0.6)
    axes[0, i].set_ylabel(f"Mean residual of $f_{mode}$ (Hz)")
    axes[1, i].set_ylabel(f"RMSE of $f_{mode}$ (Hz)")
    axes[1, i].set_xlabel("Pavement temperature, $T$ (°C)")
    axes[0, i].set_title(PANEL_LABELS[i], loc="left")
    axes[1, i].set_title(PANEL_LABELS[i + 3], loc="left")
handles, legend_labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, legend_labels, fontsize=6, ncol=5, loc="upper center", frameon=False)
fig.align_ylabels(axes[:, 0])
fig.tight_layout(pad=0.3)
fig.subplots_adjust(top=0.9, left=0.08, wspace=0.42)
fig.savefig(os.path.join(FIGURES_FOLDER, "binned_residuals_models.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 4b. Figure: validation RMSE of the network grid by architecture and alpha, with the best linear regression
# ---------------------------------------------------------------
# Architectures from the simplest to the most complex (name in the notebook, label on the axis)
ARCHITECTURES = [("10", "10"), ("30", "30"), ("30 y 30", "30-30"), ("50 y 50", "50-50"), ("100 y 100", "100-100"),
                 ("30, 30 y 30", "30-30-30"), ("50, 50 y 50", "50-50-50")]
ALPHA_STYLES = [(0.0001, "o", "tab:blue"), (0.01, "s", "tab:orange"), (0.1, "^", "tab:green"), (1, "D", "tab:red")]
fig, axes = plt.subplots(3, 1, figsize=(COLUMN_WIDTH, 4.6), sharex=True)
for i in range(3):
    mode = MODES[i]
    column = f"RMSE f{mode} (Hz)"
    ax = axes[i]
    for alpha, marker, color in ALPHA_STYLES:
        values = []
        for name, label in ARCHITECTURES:
            row = mlp_grid[(mlp_grid["Neuronas por capa oculta"].astype(str) == name) & (mlp_grid["alpha"] == alpha)]
            values.append(row[column].iloc[0])
        ax.plot(range(len(ARCHITECTURES)), values, "-", marker=marker, markersize=3, linewidth=0.8, color=color,
                label=rf"$\alpha$ = {alpha:g}")
    # Best linear regression of the mode: lowest RMSE among the options with history (pavement)
    pavement = linear_table[(linear_table["Temperatura"] == "Pavimento")
                            & (linear_table["Variables"] != "Dos pendientes (sin historia)")]
    ax.axhline(pavement[column].min(), color="black", linestyle="--", linewidth=0.8, label="Best linear regression")
    ax.set_ylabel(f"RMSE of $f_{mode}$ (Hz)")
    ax.set_title(PANEL_LABELS[i], loc="left")
    ax.grid(alpha=0.3)
axes[2].set_xticks(range(len(ARCHITECTURES)))
architecture_labels = []
for name, label in ARCHITECTURES:
    architecture_labels.append(label)
axes[2].set_xticklabels(architecture_labels, rotation=30)
axes[2].set_xlabel("Neurons per hidden layer")
handles, legend_labels = axes[0].get_legend_handles_labels()
fig.legend(handles, legend_labels, fontsize=6, ncol=3, loc="upper center", frameon=False)
fig.tight_layout(pad=0.3)
fig.subplots_adjust(top=0.9)
fig.savefig(os.path.join(FIGURES_FOLDER, "mlp_grid_rmse.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 5. Figure: validation RMSE of every candidate, threshold and chosen model (one-standard-error rule)
# ---------------------------------------------------------------
TYPE_STYLES = [("Regresión lineal", "Linear regression", "o", "tab:blue"),
               ("Red neuronal", "Neural network", "s", "tab:orange")]
fig, axes = plt.subplots(3, 1, figsize=(COLUMN_WIDTH, 4.6), sharex=True)
for i in range(3):
    mode = MODES[i]
    column = f"RMSE f{mode} (Hz)"
    ax = axes[i]
    # Candidates from the simplest (left) to the most complex (right), in the order of the rule
    ordered = candidates.sort_values(["Orden", "Tamaño", column]).reset_index(drop=True)
    for type_name, type_label, marker, color in TYPE_STYLES:
        type_rows = ordered[ordered["Tipo"] == type_name]
        ax.plot(type_rows.index, type_rows[column], marker, markersize=3, color=color, markerfacecolor="none",
                label=type_label)
    chosen = ordered[ordered[f"chosen_f{mode}"]]
    ax.plot(chosen.index[0], chosen[column].iloc[0], "*", markersize=10, color="tab:red", label="Chosen")
    threshold = ordered[f"threshold_f{mode}"].iloc[0]
    ax.axhline(threshold, color="black", linestyle="--", linewidth=0.8, label="Threshold")
    ax.set_ylabel(f"RMSE of $f_{mode}$ (Hz)")
    ax.set_title(PANEL_LABELS[i], loc="left")
    ax.grid(alpha=0.3)
    # Zoom on the best candidates: the worst linear options are left out of the axis
    low = ordered[column].min()
    ax.set_ylim(low - 0.15 * (threshold - low) - 0.001, low + 4 * (threshold - low) + 0.004)
axes[2].set_xlabel("Candidate, from the simplest to the most complex")
handles, legend_labels = axes[0].get_legend_handles_labels()
fig.legend(handles, legend_labels, fontsize=6, ncol=3, loc="upper center", frameon=False)
fig.tight_layout(pad=0.3)
fig.subplots_adjust(top=0.89)
fig.savefig(os.path.join(FIGURES_FOLDER, "one_standard_error_rule.pdf"))
plt.close(fig)


# ---------------------------------------------------------------
# 6. Figure: residuals of the chosen models from 01.07.1998
# ---------------------------------------------------------------
# Shaded background of the time blocks, with a hatch for the tests so that they are not told apart only by color
def shade_blocks(ax, start, end):
    shades = [(WINTER_TEST_START, WINTER_TEST_END, "tab:green", "...."),
              (TEST_START, PREP_START, "tab:green", "...."),
              (PREP_START, DAMAGE_START, "0.5", "////"),
              (DAMAGE_START, end, "tab:red", "xxxx")]
    for shade_start, shade_end, color, hatch in shades:
        if shade_end > start:
            ax.axvspan(max(shade_start, start), shade_end, facecolor=color, alpha=0.15, hatch=hatch,
                       edgecolor="0.6", linewidth=0)


SHADE_HANDLES = [Patch(facecolor="white", edgecolor="0.6", label="Training"),
                 Patch(facecolor="tab:green", alpha=0.15, hatch="....", edgecolor="0.6", label="Test, healthy"),
                 Patch(facecolor="0.5", alpha=0.15, hatch="////", edgecolor="0.6", label="Preparation (excluded)"),
                 Patch(facecolor="tab:red", alpha=0.15, hatch="xxxx", edgecolor="0.6", label="Test, damaged")]

ZOOM_START = pd.Timestamp("1998-07-01")
DATA_END = residuals_all["start"].max() + pd.Timedelta(days=1)
zoom = residuals_all[residuals_all["start"] >= ZOOM_START]
fig, axes = plt.subplots(3, 1, figsize=(COLUMN_WIDTH, 4.2), sharex=True)
for i in range(3):
    mode = MODES[i]
    ax = axes[i]
    shade_blocks(ax, ZOOM_START, DATA_END)
    ax.plot(zoom["start"], zoom[f"residual_f{mode}"], ".", markersize=1.5, color="black")
    ax.axhline(0, color="0.3", linewidth=0.6)
    ax.set_ylabel(f"Residual of $f_{mode}$ (Hz)")
    ax.set_title(PANEL_LABELS[i], loc="left")
    ax.grid(alpha=0.3)
axes[2].set_xlim(ZOOM_START, DATA_END)
axes[2].xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 15]))
axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
fig.legend(handles=SHADE_HANDLES, loc="upper center", ncol=2, fontsize=6, frameon=False)
fig.align_ylabels(axes)
fig.tight_layout(pad=0.3)
fig.subplots_adjust(top=0.9, left=0.17)
fig.savefig(os.path.join(FIGURES_FOLDER, "test_residuals.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 7. Figure: false-alarm episodes against detection hours for each lambda and percentile
# ---------------------------------------------------------------
LAMBDAS = [1, 0.3, 0.1, 0.05]
EPISODES = "Episodios de falsa alarma (246 días)"
HOURS = "Horas para detectar el cambio de referencia"
fig, ax = plt.subplots(figsize=(COLUMN_WIDTH, 2.4))
LAMBDA_STYLES = {1: ("o", "tab:gray"), 0.3: ("s", "tab:blue"), 0.1: ("^", "tab:red"), 0.05: ("D", "tab:green")}
for smoothing in LAMBDAS:
    rows = trade_off[(trade_off["λ"] == smoothing) & trade_off[HOURS].notna()]
    marker, color = LAMBDA_STYLES[smoothing]
    label = r"$\lambda$ = 1 (no smoothing)" if smoothing == 1 else rf"$\lambda$ = {smoothing:g}"
    ax.plot(rows[HOURS], rows[EPISODES], "-", marker=marker, markersize=4, color=color, label=label)
    for _, row in rows.iterrows():
        ax.annotate(f"{row['Percentil, p']:g}", (row[HOURS], row[EPISODES]), textcoords="offset points",
                    xytext=(3, 2), fontsize=5, color=color)
chosen_row = trade_off[(trade_off["λ"] == 0.1) & (trade_off["Percentil, p"] == 95)].iloc[0]
ax.plot(chosen_row[HOURS], chosen_row[EPISODES], "o", markersize=10, markerfacecolor="none",
        markeredgecolor="black", label="Chosen")
ax.set_xlabel("Hours to detect the reference change")
ax.set_ylabel("False-alarm episodes\nin training (246 days)")
ax.grid(alpha=0.3)
ax.legend(fontsize=5.5, loc="upper right")
fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(FIGURES_FOLDER, "smoothing_limit_trade_off.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 8. Figure: smoothed index over the whole monitoring and from 01.07.1998
# ---------------------------------------------------------------
fig, axes = plt.subplots(2, 1, figsize=(COLUMN_WIDTH, 3.6))
for i, period_start in enumerate([residuals_all["start"].min(), ZOOM_START]):
    ax = axes[i]
    period_rows = residuals_all[residuals_all["start"] >= period_start]
    shade_blocks(ax, period_start, DATA_END)
    normal = period_rows[~period_rows["alarm"]]
    alarm = period_rows[period_rows["alarm"]]
    ax.plot(normal["start"], normal["Z"], ".", markersize=1.2, color="black", label="Below the limit")
    ax.plot(alarm["start"], alarm["Z"], "x", markersize=1.8, markeredgewidth=0.5, color="tab:red",
            label="Alarm")
    ax.axhline(Z_LIMIT, color="tab:red", linestyle="--", linewidth=0.8, label=f"Limit = {Z_LIMIT:.2f}")
    ax.set_yscale("log")
    ax.set_ylabel("Smoothed index, $Z$")
    ax.set_xlim(period_start, DATA_END)
    ax.set_title(PANEL_LABELS[i], loc="left")
    ax.grid(alpha=0.3)
axes[0].xaxis.set_major_locator(mdates.MonthLocator(bymonth=[11, 1, 3, 5, 7, 9]))
axes[0].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
axes[1].xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 15]))
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
axes[1].legend(fontsize=5.5, loc="upper left", markerscale=3)
fig.legend(handles=SHADE_HANDLES, loc="upper center", ncol=2, fontsize=6, frameon=False)
fig.tight_layout(pad=0.3)
fig.subplots_adjust(top=0.88)
fig.savefig(os.path.join(FIGURES_FOLDER, "detection_index.pdf"))
plt.close(fig)

# ---------------------------------------------------------------
# 9. Figure: ROC curves of Z and D2 with the test blocks
# ---------------------------------------------------------------
point = (key_numbers["chosen_limit_false_alarm_percent"]["value"] / 100,
         key_numbers["chosen_limit_detection_percent"]["value"] / 100)
fig, ax = plt.subplots(figsize=(COLUMN_WIDTH, 2.4))
inset = ax.inset_axes([0.33, 0.4, 0.4, 0.45])      # zoom on the upper left corner
for column, label, style in [("Z", r"$Z$ (smoothed, $\lambda$ = 0.1)", "-"), ("D2", "$D^2$ (not smoothed)", "--")]:
    curve = roc[roc["indicator"] == column]
    auc = curve["auc"].iloc[0]
    for target in [ax, inset]:
        target.plot(curve["false_alarm_rate"], curve["detection_rate"], style, color="black", linewidth=1,
                    label=f"{label}, AUC = {auc:.3f}")
for target in [ax, inset]:
    target.plot(point[0], point[1], "o", markersize=5, markerfacecolor="tab:red", markeredgecolor="black",
                label="Chosen limit")
inset.set_xlim(0, 0.2)
inset.set_ylim(0.8, 1.005)
inset.tick_params(labelsize=5)
inset.grid(alpha=0.3)
ax.indicate_inset_zoom(inset, edgecolor="0.4")
ax.plot([0, 1], [0, 1], ":", color="gray", linewidth=0.8)
ax.set_xlabel("False-alarm rate (healthy test measurements)")
ax.set_ylabel("Detection rate\n(damaged measurements)")
ax.grid(alpha=0.3)
ax.legend(fontsize=6, loc="lower right")
fig.tight_layout(pad=0.3)
fig.savefig(os.path.join(FIGURES_FOLDER, "roc_curve.pdf"))
plt.close(fig)
print("Figures saved in", FIGURES_FOLDER)
