"""Model training and comparison interfaces for fraud detection."""

import pandas as pd


def train_and_compare_models(
    features: pd.DataFrame,
    labels: pd.Series,
) -> pd.DataFrame:
    """Train candidate classifiers and return a comparable results table."""
    raise NotImplementedError("Model selection and training are pending implementation.")
