# Input data of the reliability project (Z24)

Input files of the calculation notebook. They are the already processed input data from the hourly measurements of the monitoring system (EMS) of the Z24 bridge.

| File | Content |
|---|---|
| `ems_natural_frequencies.csv` | Natural frequencies of modes 1 to 3 and their MAC for each hourly EMS measurement, with a flag for the healthy bridge. In the damaged block, the `recovered_f1` to `recovered_f3` columns mark the frequencies recovered without the MAC ≥ 0.7 filter, and the `other_mode_*` columns give the peaks excluded as belonging to another mode (frequency and MAC). |
| `all_blocks_detection.csv` | One row per measurement used: start time, data block, pavement temperature `T_pav`, residual of the neural network for each mode (`residual_f1` to `residual_f3`), `D2`, `Z` and alarm, damage stage (`stage`), whether the measurement was recovered (`recovered`) and whether it is doubtful (`doubtful`, damaged measurement with a recovered mode of MAC < 0.5). |
| `ems_inventory.csv` | Inventory of the 5653 EMS measurements: file, code, channels, start time and the temperatures and environmental readings of each sensor. |
