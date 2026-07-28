# Smart HDB Resale Price Advisor

This individual MLDP project predicts a reasonable HDB resale price from flat
characteristics and helps a buyer compare an asking price with the model's
estimate. It uses the official HDB resale transaction dataset from data.gov.sg.

## Final held-out result

- Tuned model: Random Forest Regressor
- Test MAE: S$28,825
- Test RMSE: S$42,725
- Test R2: 0.949
- MAE improvement over the median baseline: 80.4%

## Live application

- Streamlit: [Smart HDB Resale Price Advisor](https://fprudfat5sbwnhlvk6nwx6.streamlit.app/)
- Source code: [GitHub repository](https://github.com/yichengwang-916/mldp-hdb-resale-price-advisor)

## Project files

- `MLDP Program Codes Submission Template.ipynb`: completed and executed supplied template
- `Wang_Yicheng_2502677D_MLDP_Project.ipynb`: identical student-named submission copy
- `app.py`: Streamlit application
- `data/hdb_resale_prices.csv`: official source dataset
- `artifacts/model_bundle.joblib`: trained preprocessing and regression pipeline
- `artifacts/model_metrics.json`: final held-out test metrics
- `figures/`: EDA and model-evaluation figures
- `Wang Yicheng_2502677D.docx`: submission evidence document

## Run in VS Code

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The app will normally open at `http://localhost:8501`.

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
