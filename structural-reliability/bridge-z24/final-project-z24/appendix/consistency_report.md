# Consistency report

Paper: `paper/z24_early_damage_detection.tex`. Numbers: `results/key_numbers.json`. Correspondence: `appendix/mapping.csv`.

## 1. Numbers of the notebook in the paper

414 of 453 numbers appear in the paper as calculated.

Numbers not found, written with the decimals of the paper, in the part of the paper where they are quoted (check the text: the paper may give a different value, round it differently or describe it in words):

| Number | Notebook value | Part of the paper |
|---|---|---|
| `preparation_median_change_f2_percent` | -4.7 | `subsection:Limpieza de datos` |
| `training_below_zero_percent` | 16 | `sec:selection-criterion` |
| `pavement_2s_rmse_ratio_below_above_f1` | 3.1 | `sec:results-initial` |
| `two_slope_theta2_f1` | -0.0855 | `sec:results-initial` |
| `pavement_2s_rmse_ratio_below_above_f2` | 2.1 | `sec:results-initial` |
| `two_slope_theta2_f2` | -0.1203 | `sec:results-initial` |
| `two_slope_slope_ratio_f2` | -71 | `sec:results-initial` |
| `pavement_2s_mean_below_minus3_text_f2` | 0.00 | `sec:results-initial` |
| `pavement_2s_rmse_ratio_below_above_f3` | 2.0 | `sec:results-initial` |
| `two_slope_theta2_f3` | -0.2155 | `sec:results-initial` |
| `linear_T_slab_no_history_rmse_f1` | 0.0376 | `sec:results-models` |
| `linear_T_slab_no_history_rmse_f2` | 0.0814 | `sec:results-models` |
| `linear_T_slab_no_history_rmse_f3` | 0.1199 | `sec:results-models` |
| `linear_freezing_mean_below_minus3_f2` | -0.016 | `sec:results-models` |
| `grid_deep_layers_mean_rmse_spread_f2` | 0.001 | `sec:results-models` |
| `zone_two_slope_rmse_3_to_25_f1` | 0.0226 | `tab:model-types` |
| `zone_linear_history_rmse_3_to_25_f1` | 0.0198 | `tab:model-types` |
| `zone_linear_history_sqrtI_rmse_3_to_25_f1` | 0.0254 | `tab:model-types` |
| `zone_best_network_rmse_3_to_25_f1` | 0.0176 | `tab:model-types` |
| `zone_chosen_network_rmse_3_to_25_f1` | 0.0184 | `tab:model-types` |
| `zone_two_slope_rmse_3_to_25_f2` | 0.0630 | `tab:model-types` |
| `zone_linear_history_rmse_3_to_25_f2` | 0.0557 | `tab:model-types` |
| `zone_linear_history_sqrtI_rmse_3_to_25_f2` | 0.0549 | `tab:model-types` |
| `zone_best_network_rmse_3_to_25_f2` | 0.0549 | `tab:model-types` |
| `zone_chosen_network_rmse_3_to_25_f2` | 0.0551 | `tab:model-types` |
| `zone_two_slope_rmse_3_to_25_f3` | 0.0958 | `tab:model-types` |
| `zone_linear_history_rmse_3_to_25_f3` | 0.0932 | `tab:model-types` |
| `zone_linear_history_sqrtI_rmse_3_to_25_f3` | 0.0987 | `tab:model-types` |
| `zone_best_network_rmse_3_to_25_f3` | 0.0890 | `tab:model-types` |
| `zone_chosen_network_rmse_3_to_25_f3` | 0.0902 | `tab:model-types` |
| `chosen_fit_over_cv_ratio_f1` | 0.66 | `sec:results-selection` |
| `nn_no_sqrtI_rmse_below_zero_f1` | 0.0563 | `sec:results-selection` |
| `chosen_fit_over_cv_ratio_f2` | 0.88 | `sec:results-selection` |
| `nn_no_sqrtI_rmse_below_zero_f2` | 0.1061 | `sec:results-selection` |
| `chosen_fit_over_cv_ratio_f3` | 0.90 | `sec:results-selection` |
| `nn_no_sqrtI_rmse_below_zero_f3` | 0.1466 | `sec:results-selection` |
| `beyond_3sd_percent_f2` | 1.5 | `sec:results-index` |
| `damaged_first_two_days_D2_max` | 25 | `sec:results-detection` |
| `damaged_mean_residual_f2_drop` | 0.41 | `sec:results-linear` |

## 2. Tables and figures of the paper without a row in mapping.csv

All the tables and figures have a row in mapping.csv.

Tables and figures without code in the notebook (block "none" in mapping.csv):

- Fig. 1: drawing, paper/make_figures.py
- Fig. 2: drawing, paper/make_figures.py
- Table 1: source: data documentation, no code
- Table 11: notebook/paper_results.ipynb, section 2

## 3. Cells of mapping.csv without the header or tag of their block

All the cells agree with the notebook.
