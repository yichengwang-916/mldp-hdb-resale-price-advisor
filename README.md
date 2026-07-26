# Smart HDB Resale Price Advisor

This individual MLDP project predicts a reasonable HDB resale price from flat
characteristics and helps a buyer compare an asking price with the model's
estimate. It uses the official HDB resale transaction dataset from data.gov.sg.

## Project files

- `Wang_Yicheng_2502677D_MLDP_Project.ipynb`: executed student-template notebook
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

## Important limitation

This is a decision-support estimate, not an official HDB valuation or financial
advice. It does not include every price driver, such as exact unit condition,
renovation quality, distance to transport, or temporary policy changes.

