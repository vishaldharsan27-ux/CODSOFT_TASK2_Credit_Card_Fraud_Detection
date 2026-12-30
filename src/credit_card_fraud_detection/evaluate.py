"""Model evaluation interfaces for fraud detection."""

import pandas as pd


def evaluate_model(
    model: object,
    features: pd.DataFrame,
    labels: pd.Series,
) -> dict[str, float]:
    """Calculate evaluation metrics for predictions on labeled transactions."""
    raise NotImplementedError("Evaluation metrics are pending implementation.")
