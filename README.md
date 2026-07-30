# Smart HDB Resale Price Advisor

This individual MLDP project predicts a reasonable HDB resale price from flat
characteristics and helps a buyer compare an asking price with the model's
estimate. It uses the official HDB resale transaction dataset from data.gov.sg.

## Final held-out result

- Selected model: Random Forest Regressor with 100 trees
- Test MAE: S$27,616
- Test RMSE: S$40,684
- Test R2: 0.954
- MAE improvement over the median baseline: 81.2%

RandomizedSearchCV was completed as required, but its sampled settings made
validation MAE S$1,131 worse. The final choice therefore keeps the stronger
untuned Random Forest instead of claiming that tuning helped when it did not.

## Model-development timeline

| Stage | Model or change | Validation evidence | Decision |
|---:|---|---:|---|
| 1 | Median baseline | MAE S$147,043 | Establish the minimum benchmark |
| 2 | Linear Regression | MAE S$52,580 | Keep as an interpretable benchmark |
| 3 | Decision Tree | MAE S$40,080 | Reject because of a S$38,798 train-validation gap |
| 4 | Random Forest | MAE S$30,889 | Best candidate algorithm |
| 5 | Gradient Boosting | MAE S$49,880 | Weaker than Random Forest |
| 6 | Engineered Random Forest | MAE improved by S$2,355 | Retain transparent engineered features |
| 7 | RandomizedSearchCV | MAE worsened by S$1,131 | Keep the untuned 100-tree forest |
| 8 | Final untouched test | MAE S$27,616 | Save and deploy the selected pipeline |

## Live application

- Streamlit: [Smart HDB Resale Price Advisor](https://fprudfat5sbwnhlvk6nwx6.streamlit.app/)
- Source code: [GitHub repository](https://github.com/yichengwang-916/mldp-hdb-resale-price-advisor)

## Project files

- `MLDP Program Codes Submission Template.ipynb`: completed and executed supplied template
- `Wang_Yicheng_2502677D_MLDP_Project.ipynb`: identical student-named submission copy
- `MODEL_DEVELOPMENT_TIMELINE.md`: readable experiment and decision timeline
- `app.py`: Streamlit application
- `data/hdb_resale_prices.csv`: official source dataset
- `artifacts/model_bundle.joblib`: trained preprocessing and regression pipeline
- `artifacts/model_metrics.json`: final held-out test metrics
- `artifacts/model_comparison.csv`: validation results for every candidate model
- `artifacts/development_log.csv`: chronological experiment evidence and decisions
- `Wang Yicheng_2502677D.docx`: submission evidence document

The final LMS ZIP also includes the small supporting files required to run the
notebook and Streamlit app. Separate figure PNGs are excluded because the
figures are already embedded in the executed notebook and Word report. Test
files remain in the GitHub repository but are not required submission files.

## Run in VS Code

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The app will normally open at `http://localhost:8501`.

To inspect the development progression in VS Code, open the student notebook
and read its numbered experiment cells from top to bottom. For the Git history,
select the notebook in Explorer and expand **Timeline** near the bottom of the
Explorer panel. The commits separately show the baseline, Linear Regression,
tree and ensemble comparison, feature engineering, tuning, and final selection
stages.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

The tests cover feature parsing, prediction-frame construction, blank-form
validation, and a completed prediction workflow.

## Important limitation

This is a decision-support estimate, not an official HDB valuation or financial
advice. It does not include every price driver, such as exact unit condition,
renovation quality, distance to transport, or temporary policy changes.
