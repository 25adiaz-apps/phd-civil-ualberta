# Consistency report

Paper: `paper/z24_early_damage_detection.tex`. Numbers: `results/key_numbers.json`. Correspondence: `appendix/mapping.csv`.

## 1. Numbers of the notebook in the paper

265 of 288 numbers appear in the paper as calculated.

Numbers not found, written with the decimals of the paper, in the part of the paper where they are quoted (check the text: the paper may give a different value, round it differently or describe it in words):

| Number | Notebook value | Part of the paper |
|---|---|---|
| `preparation_median_change_f2_percent` | -4.7 | `subsection:Limpieza de datos` |
| `pavement_2s_rmse_ratio_below_above_f1` | 3.1 | `sec:results-initial` |
| `pavement_minus_slab_2s_rmse_f1` | 0.003 | `sec:results-initial` |
| `two_slope_theta2_f1` | -0.0855 | `sec:results-initial` |
| `pavement_2s_rmse_ratio_below_above_f2` | 2.1 | `sec:results-initial` |
| `two_slope_theta2_f2` | -0.1203 | `sec:results-initial` |
| `two_slope_slope_ratio_f2` | -71 | `sec:results-initial` |
| `pavement_2s_max_residual_near_zero_f2` | 0.59 | `sec:results-initial` |
| `pavement_2s_mean_below_minus3_text_f2` | 0.00 | `sec:results-initial` |
| `pavement_2s_rmse_ratio_below_above_f3` | 2.0 | `sec:results-initial` |
| `two_slope_theta2_f3` | -0.2155 | `sec:results-initial` |
| `pavement_2s_max_residual_near_zero_f3` | 0.52 | `sec:results-initial` |
| `linear_T_slab_no_history_rmse_f1` | 0.0376 | `sec:results-models` |
| `linear_T_slab_no_history_rmse_f2` | 0.0814 | `sec:results-models` |
| `linear_T_slab_no_history_rmse_f3` | 0.1199 | `sec:results-models` |
| `linear_freezing_mean_below_minus3_f2` | -0.016 | `sec:results-models` |
| `grid_deep_layers_mean_rmse_spread_f2` | 0.001 | `sec:results-models` |
| `summer_test_residual_mean_f1` | -0.009 | `tab:block-residuals` |
| `summer_test_residual_mean_f3` | 0.027 | `tab:block-residuals` |
| `damaged_test_residual_mean_f2` | -0.410 | `tab:block-residuals` |
| `summer_test_min_residual_f1` | -0.32 | `sec:results-detection` |
| `residual_correlation_min` | 0.26 | `sec:results-detection` |
| `beyond_3sd_percent_f2` | 1.5 | `sec:results-detection` |

## 2. Tables and figures of the paper without a row in mapping.csv

All the tables and figures have a row in mapping.csv.

Tables and figures without code in the notebook (block "none" in mapping.csv):

- Fig. 1: drawing, paper/make_figures.py
- Fig. 2: drawing, paper/make_figures.py
- Table 2: source: data documentation, no code

## 3. Cells of mapping.csv without the header or tag of their block

All the cells agree with the notebook.
