"""Inference interfaces for fraud detection."""

from pathlib import Path

import pandas as pd


def predict_transactions(
    model_path: Path,
    transactions: pd.DataFrame,
) -> pd.Series:
    """Load a saved model and predict labels for supplied transactions."""
    raise NotImplementedError("Model loading and inference are pending implementation.")
