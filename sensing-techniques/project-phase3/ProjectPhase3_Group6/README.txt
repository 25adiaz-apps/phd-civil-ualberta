================================================================================
PROJECT PHASE 3 - MACHINE LEARNING FOR ANOMALY DETECTION
K-Means Clustering on Healthy Data
================================================================================
Course      : CIV E 789 - Sensing Techniques and Data Analytics, Fall 2026
Instructor  : Mohammad Talebi-Kalaleh, Ph.D., University of Alberta
Group       : 6
Members     : Amilcar Diaz     (CCID: adiazgar)
              Alexander Jordan (CCID: ajordan2)

--------------------------------------------------------------------------------
ASSIGNED SENSORS
--------------------------------------------------------------------------------
Span 1 (0-20 m)  : S2  (x =   7.5 m), S4  (x =  17.5 m)
Span 2 (20-60 m) : S6  (x =  27.5 m), S9  (x =  42.5 m), S12 (x =  57.5 m)
Span 3 (60-120 m): S15 (x =  72.5 m), S18 (x =  87.5 m), S21 (x = 102.5 m),
                   S24 (x = 117.5 m)
Data: 200 intact records (split with seed 6 into 100 fit, 50 calibration and
50 test) and 50 records each for damage1 and damage2. Features: f1, f2, f3 and
MAC1, MAC2, MAC3, with the MAC computed at the 9 assigned sensors against the
mean mode shapes of the fit records. Detector F uses f1, f2, f3; Detector FM
uses all six features. Both detectors use k = 1.

--------------------------------------------------------------------------------
FILE DESCRIPTIONS
--------------------------------------------------------------------------------
ProjectPhase3_Group6/
  Main.ipynb        Complete analysis notebook: Section 0 (setup), Parts A to
                    C and the note on the use of generative AI. Run top to
                    bottom. It writes every figure to figures/ and every CSV
                    table to results/.
  README.txt        This file.
  phase3_modal_data.json
  phase3_kmeans_starter.py
                    Data file and starter code provided with the assignment.
                    Not part of the structure requested in the assignment;
                    they are included so the notebook runs as delivered.

  figures/part-b/   Every figure the notebook produces, 300 DPI PNG, one per
                    numbered figure.
      fig1_b1_modal_features.png              Figure 1  - B1 scatter plots
      fig2_b2_elbow_silhouette_grid.png       Figure 2  - B2 elbow/silhouette
      fig3_b2_detectorF_clusters.png          Figure 3  - B2 clusters (k = 1, 4)
      B3_score_histograms.png                 Figure 4  - B3 score histograms
      B4_confusion_matrices.png               Figure 5  - B4 confusion matrices
      B4_roc_curves.png                       Figure 6  - B4 ROC curves
      B4_feature_dispersion.png               Figure 7  - B4 standardized features
      B5_effect_of_k.png                      Figure 8  - B5 AUC and recall vs k
      B5_scores_k1_k8.png                     Figure 9  - B5 scores, k = 1 and 8
      B6_score_boxplot.png                    Figure 10 - B6 score box plot
      B6_feature_shifts.png                   Figure 11 - B6 feature shifts

  results/          Numerical outputs as CSV, one file per result table.
      B3_threshold_false_alarms.csv           Table 5  - threshold, false alarms
      B4_performance.csv                      Table 7  - performance table
      B5_k_sweep.csv                          Table 8  - k sweep and Mahalanobis
      B6_mean_scores.csv                      Table 9  - mean score per group
      B6_feature_shifts.csv                   Table 10 - standardized shifts
      C1_threshold_options.csv                Table 11 - lower thresholds

--------------------------------------------------------------------------------
HOW TO RUN THIS NOTEBOOK
--------------------------------------------------------------------------------

REQUIREMENTS
    python >= 3.10 with:
        numpy  pandas  matplotlib  scikit-learn  jupyter

        pip install numpy pandas matplotlib scikit-learn jupyter

RUNNING IT
    1. Open Main.ipynb. phase3_modal_data.json and phase3_kmeans_starter.py
       must be in the same folder.
    2. Kernel -> Restart Kernel and Run All Cells.

    figures/ and results/ are created by the notebook if they do not exist.
    The split (seed 6) and KMeans (fixed random_state) are reproducible.
