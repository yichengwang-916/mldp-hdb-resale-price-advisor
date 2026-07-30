"""Streamlit application for the Smart HDB Resale Price Advisor."""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from src.project_utils import DATASET_URL, prediction_frame


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "artifacts" / "model_bundle.joblib"
REFERENCE_PATH = BASE_DIR / "artifacts" / "market_reference.csv"
IMPORTANCE_PATH = BASE_DIR / "artifacts" / "feature_importance.csv"


st.set_page_config(
    page_title="Smart HDB Resale Price Advisor",
    page_icon=None,
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --advisor-green: #12664f;
        --advisor-coral: #d65a4a;
        --advisor-ink: #17212b;
        --advisor-soft: #f4f7f6;
        --advisor-line: #d8e2df;
    }
    .stApp { color: var(--advisor-ink); }
    [data-testid="stHeader"] { background: rgba(255, 255, 255, 0.96); }
    [data-testid="stToolbar"], [data-testid="stStatusWidget"] { visibility: hidden; }
    h1, h2, h3 { letter-spacing: 0; }
    h1 { color: var(--advisor-ink); }
    div[data-testid="stMetric"] {
        border: 1px solid var(--advisor-line);
        border-left: 4px solid var(--advisor-green);
        border-radius: 6px;
        padding: 0.75rem 0.9rem;
        background: #ffffff;
    }
    div[data-testid="stForm"] {
        border: 1px solid var(--advisor-line);
        border-radius: 8px;
        padding: 1rem 1rem 0.25rem 1rem;
        background: var(--advisor-soft);
    }
    .advisor-note {
        border-left: 4px solid var(--advisor-coral);
        padding: 0.7rem 0.9rem;
        background: #fff7f5;
        border-radius: 0 6px 6px 0;
        margin: 0.5rem 0 1rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_model_bundle() -> dict:
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_supporting_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    market_reference = pd.read_csv(REFERENCE_PATH)
    feature_importance = pd.read_csv(IMPORTANCE_PATH)
    return market_reference, feature_importance


def compact_currency(value: float) -> str:
    """Keep range labels readable inside responsive metric cards."""
    if value >= 1_000_000:
        return f"S${value / 1_000_000:.2f}m"
    if value >= 1_000:
        return f"S${value / 1_000:.0f}k"
    return f"S${value:,.0f}"


if not MODEL_PATH.exists():
    st.error("The trained model is missing. Run the project notebook before starting the app.")
    st.stop()

bundle = load_model_bundle()
market_reference, feature_importance = load_supporting_data()
metadata = bundle["metadata"]
model = bundle["model"]
mae = float(bundle["metrics"]["test_mae"])

st.title("Smart HDB Resale Price Advisor")
st.caption(
    "Estimate a fair resale price and compare it with an asking price using official HDB transaction data."
)

latest_year = int(metadata["latest_year"])
latest_month = int(metadata["latest_month"])

with st.form("price_advisor_form"):
    st.subheader("Flat details")
    first_row = st.columns(2)
    with first_row[0]:
        town = st.selectbox(
            "Town",
            metadata["towns"],
            index=None,
            placeholder="Choose a town",
        )
        flat_type = st.selectbox(
            "Flat type",
            metadata["flat_types"],
            index=None,
            placeholder="Choose a flat type",
        )
    with first_row[1]:
        storey_range = st.selectbox(
            "Storey range",
            metadata["storey_ranges"],
            index=None,
            placeholder="Choose a storey range",
        )
        flat_model = st.selectbox(
            "Flat model",
            metadata["flat_models"],
            index=None,
            placeholder="Choose a flat model",
        )

    second_row = st.columns(3)
    with second_row[0]:
        floor_area_sqm = st.number_input(
            "Floor area (sqm)",
            min_value=float(metadata["floor_area_min"]),
            max_value=float(metadata["floor_area_max"]),
            value=90.0,
            step=1.0,
        )
    with second_row[1]:
        remaining_lease_years = st.slider(
            "Remaining lease (years)",
            min_value=int(metadata["lease_min"]),
            max_value=int(metadata["lease_max"]),
            value=min(75, int(metadata["lease_max"])),
        )
    with second_row[2]:
        asking_price = st.number_input(
            "Seller's asking price (S$), optional",
            min_value=0,
            value=0,
            step=10_000,
            help="The price requested by the seller. It is not used to calculate the model estimate.",
        )
        st.caption(
            "Used only to compare the listing with the model estimate. "
            "Leave it at 0 to skip the comparison."
        )

    with st.expander("Transaction date"):
        date_columns = st.columns(2)
        with date_columns[0]:
            transaction_year = st.selectbox(
                "Year",
                metadata["transaction_years"],
                index=len(metadata["transaction_years"]) - 1,
            )
        valid_months = list(range(1, 13))
        if transaction_year == latest_year:
            valid_months = list(range(1, latest_month + 1))
        with date_columns[1]:
            default_month_index = valid_months.index(latest_month) if latest_month in valid_months else 0
            transaction_month = st.selectbox(
                "Month",
                valid_months,
                index=default_month_index,
                format_func=lambda month: pd.Timestamp(2000, month, 1).strftime("%B"),
            )

    submitted = st.form_submit_button("Estimate fair price", width="stretch")

if not submitted:
    st.markdown(
        '<div class="advisor-note">Choose the four flat categories above, then select <b>Estimate fair price</b>.</div>',
        unsafe_allow_html=True,
    )
else:
    missing_labels = [
        label
        for label, value in {
            "Town": town,
            "Flat type": flat_type,
            "Storey range": storey_range,
            "Flat model": flat_model,
        }.items()
        if value is None
    ]

    if missing_labels:
        st.error("Please select: " + ", ".join(missing_labels) + ".")
    else:
        expected_range = metadata["floor_area_by_flat_type"].get(flat_type)
        if expected_range and not (
            expected_range["min"] <= floor_area_sqm <= expected_range["max"]
        ):
            st.error(
                f"The floor area is outside the observed range for {flat_type} "
                f"({expected_range['min']:.0f} to {expected_range['max']:.0f} sqm)."
            )
            st.stop()

        if expected_range and not (
            expected_range["p10"] <= floor_area_sqm <= expected_range["p90"]
        ):
            st.warning(
                "This floor area is unusual for the selected flat type, so the estimate may be less reliable."
            )

        input_df = prediction_frame(
            transaction_year=transaction_year,
            transaction_month=transaction_month,
            town=town,
            flat_type=flat_type,
            storey_range=storey_range,
            floor_area_sqm=floor_area_sqm,
            flat_model=flat_model,
            remaining_lease_years=remaining_lease_years,
        )
        prediction = float(model.predict(input_df)[0])
        guide_low = max(0.0, prediction - mae)
        guide_high = prediction + mae

        st.subheader("Price guidance")
        result_columns = st.columns(3)
        result_columns[0].metric("Model estimate", f"S${prediction:,.0f}")
        result_columns[1].metric(
            "Typical error guide",
            f"{compact_currency(guide_low)} - {compact_currency(guide_high)}",
        )

        comparable = market_reference[
            (market_reference["town"] == town)
            & (market_reference["flat_type"] == flat_type)
        ]
        if not comparable.empty:
            market_median = float(comparable.iloc[0]["median_resale_price"])
            market_count = int(comparable.iloc[0]["transaction_count"])
            result_columns[2].metric(
                "Recent group median",
                f"S${market_median:,.0f}",
                help=f"Median of {market_count:,} recent transactions with the same town and flat type.",
            )
        else:
            result_columns[2].metric("Recent group median", "Not available")

        if asking_price > 0:
            difference = float(asking_price) - prediction
            difference_pct = difference / prediction
            if difference_pct > 0.05:
                verdict = "Above the model estimate"
            elif difference_pct < -0.05:
                verdict = "Below the model estimate"
            else:
                verdict = "Near the model estimate"

            st.markdown(f"#### Asking-price check: {verdict}")
            st.write(
                f"The asking price is **S${abs(difference):,.0f} "
                f"({'higher' if difference > 0 else 'lower'})** than the model estimate "
                f"({abs(difference_pct):.1%})."
            )

        st.info(
            "The error guide is the final model's average test error, not a guaranteed confidence interval. "
            "Use the result together with an official valuation and property inspection."
        )

with st.expander("Model evidence and limitations"):
    evidence_columns = st.columns(2)
    with evidence_columns[0]:
        st.write("**Held-out test performance**")
        st.write(f"MAE: S${mae:,.0f}")
        st.write(f"RMSE: S${bundle['metrics']['test_rmse']:,.0f}")
        st.write(f"R-squared: {bundle['metrics']['test_r2']:.3f}")
    with evidence_columns[1]:
        st.write("**Most influential model inputs**")
        st.dataframe(
            feature_importance.head(8),
            hide_index=True,
            width="stretch",
        )
    st.write(
        "The model does not know the exact unit condition, renovation quality, precise distance to transport, "
        "view, orientation, buyer urgency, or future policy and market changes."
    )
    st.link_button("View the official HDB dataset", DATASET_URL)
