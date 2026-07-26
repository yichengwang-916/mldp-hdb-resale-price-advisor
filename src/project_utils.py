"""Feature preparation shared by the notebook and Streamlit application."""

from __future__ import annotations

import re
from typing import Iterable

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


DATASET_ID = "d_8b84c4ee58e3cfc0ece0d773c8ca6abc"
DATASET_URL = f"https://data.gov.sg/datasets/{DATASET_ID}/view"

BASIC_FEATURES = [
    "transaction_year",
    "transaction_month",
    "town",
    "flat_type",
    "storey_range",
    "floor_area_sqm",
    "flat_model",
    "lease_commence_date",
]

ENGINEERED_NUMERIC_FEATURES = [
    "month_index",
    "floor_area_sqm",
    "storey_mid",
    "remaining_lease_years",
    "flat_age",
]

ENGINEERED_CATEGORICAL_FEATURES = [
    "town",
    "flat_type",
    "flat_model",
    "town_flat_type",
]

ENGINEERED_FEATURES = ENGINEERED_NUMERIC_FEATURES + ENGINEERED_CATEGORICAL_FEATURES


def parse_storey_mid(value: str) -> float:
    """Convert a range such as '10 TO 12' into its midpoint, 11."""
    numbers = [int(item) for item in re.findall(r"\d+", str(value))]
    if len(numbers) < 2:
        raise ValueError(f"Unexpected storey range: {value!r}")
    return sum(numbers[:2]) / 2


def parse_remaining_lease(value: str) -> float:
    """Convert '61 years 04 months' into decimal years."""
    text = str(value).lower()
    years_match = re.search(r"(\d+)\s+year", text)
    months_match = re.search(r"(\d+)\s+month", text)
    if years_match is None:
        raise ValueError(f"Unexpected remaining lease value: {value!r}")
    years = int(years_match.group(1))
    months = int(months_match.group(1)) if months_match else 0
    return years + months / 12


def prepare_features(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Create transparent, domain-relevant features from the HDB columns."""
    df = raw_df.copy()
    transaction_date = pd.to_datetime(df["month"], format="%Y-%m")
    df["transaction_year"] = transaction_date.dt.year
    df["transaction_month"] = transaction_date.dt.month
    df["month_index"] = (
        (df["transaction_year"] - 2017) * 12 + df["transaction_month"] - 1
    )
    df["storey_mid"] = df["storey_range"].map(parse_storey_mid)
    df["remaining_lease_years"] = df["remaining_lease"].map(parse_remaining_lease)
    df["flat_age"] = df["transaction_year"] - df["lease_commence_date"]
    df["town_flat_type"] = df["town"].astype(str) + " | " + df["flat_type"].astype(str)
    return df


def build_preprocessor(
    numeric_features: Iterable[str], categorical_features: Iterable[str]
) -> ColumnTransformer:
    """One-hot encode nominal data while retaining numeric columns unchanged."""
    return ColumnTransformer(
        transformers=[
            ("numeric", "passthrough", list(numeric_features)),
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore", drop="first"),
                list(categorical_features),
            ),
        ],
        remainder="drop",
    )


def build_model_pipeline(model) -> Pipeline:
    """Create the reproducible preprocessing-and-model pipeline."""
    return Pipeline(
        steps=[
            (
                "preprocess",
                build_preprocessor(
                    ENGINEERED_NUMERIC_FEATURES,
                    ENGINEERED_CATEGORICAL_FEATURES,
                ),
            ),
            ("model", model),
        ]
    )


def prediction_frame(
    *,
    transaction_year: int,
    transaction_month: int,
    town: str,
    flat_type: str,
    storey_range: str,
    floor_area_sqm: float,
    flat_model: str,
    remaining_lease_years: float,
) -> pd.DataFrame:
    """Build one model-ready row from user-friendly application inputs."""
    storey_mid = parse_storey_mid(storey_range)
    flat_age = max(0.0, 99.0 - float(remaining_lease_years))
    return pd.DataFrame(
        [
            {
                "month_index": (int(transaction_year) - 2017) * 12
                + int(transaction_month)
                - 1,
                "floor_area_sqm": float(floor_area_sqm),
                "storey_mid": storey_mid,
                "remaining_lease_years": float(remaining_lease_years),
                "flat_age": flat_age,
                "town": town,
                "flat_type": flat_type,
                "flat_model": flat_model,
                "town_flat_type": f"{town} | {flat_type}",
            }
        ],
        columns=ENGINEERED_FEATURES,
    )

