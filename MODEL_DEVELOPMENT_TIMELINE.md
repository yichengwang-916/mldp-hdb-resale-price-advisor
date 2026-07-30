# Model Development Timeline

This file mirrors the numbered experiment stages in the executed notebook.
Open `Wang_Yicheng_2502677D_MLDP_Project.ipynb` in VS Code to see each code change, output, comparison, and decision in order.

## How to view the Git timeline in VS Code

1. Open the notebook in VS Code.
2. Open the Explorer panel and expand **Timeline** near the bottom.
3. The separate project commits show the baseline, model comparison, refinement, and final evaluation stages.

## Experiment Results

| Stage | Change | Evidence | Decision |
|---:|---|---|---|
| 1 | Median baseline | Validation MAE S$147,043 | A learned model must improve this result. |
| 2 | Linear Regression | Validation MAE S$52,580 | Keep as the interpretable linear benchmark. |
| 3 | Decision Tree | Validation MAE S$40,080; gap S$38,798 | Do not select the single tree if the gap shows overfitting. |
| 4 | Random Forest | Validation MAE S$30,889 | Keep as a stable nonlinear ensemble candidate. |
| 5 | Gradient Boosting | Validation MAE S$49,880 | Compare with Random Forest using the same rows and metrics. |
| 6 | Candidate model comparison | Best untuned: Random Forest; validation MAE S$30,889 | Advance Random Forest based on measured performance and deployment needs. |
| 7 | Added month, storey, lease, age, and town-flat-type features | Validation MAE reduction S$2,355 | Retain transparent engineered features for deployment. |
| 8 | RandomizedSearchCV across four hyperparameters | Best CV MAE S$36,345; validation change S$1,131 | Keep the untuned 100-tree forest because the sampled tuning result increased validation MAE by S$1,131. |
| 9 | Final untouched test evaluation | MAE S$27,616; RMSE S$40,684; R2 0.954 | Save pipeline for Streamlit deployment. |
