# Independent verification

The uploaded archive’s original scripts and outputs are preserved. The review independently reran extraction, quality assessment, the SQL database, figures and forecasting. The regenerated CSV matched the original records; SQLite output matched the clean CSV. Keys were unique and missing earnings coincided with missing affordability ratios.

Statsmodels was unavailable in the review environment, so regression verification instead used NumPy/SciPy: residualization on the relevant dummy controls (Frisch–Waugh–Lovell), least-squares coefficients, authority-clustered sandwich standard errors with finite-sample correction and normal-reference confidence intervals. Estimates matched the original CSV to numerical tolerance. See `verified_econometrics.csv`. To repeat the independent check, run `python audit/verify_econometrics.py` from the project root after generating the standard outputs.

The validation split comprised 951 observations, the training split 4,754 and the held-out test split 951. Persistence and linear regression matched the submitted forecast results; random forest differed slightly, possibly due to environment differences, with the same ranking. See `forecasting_rerun.csv` and `forecast_rerun.txt`. The original environment was not fully pinned; reruns are not guaranteed to be bit-for-bit identical.

The regional and annual summaries correspond to the report’s figures. They are descriptive unweighted statistics, not ONS published regional aggregate ratios. This audit is an independent computational check, not external peer review.
