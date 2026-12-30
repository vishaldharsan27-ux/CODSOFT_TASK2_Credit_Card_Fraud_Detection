"""Data loading and preparation interfaces for fraud detection."""

from pathlib import Path

import pandas as pd


def load_dataset(path: Path) -> pd.DataFrame:
    """Load a transaction dataset from the supplied path."""
    raise NotImplementedError("Dataset format and loading behavior are pending implementation.")


def prepare_data(
    data: pd.DataFrame,
    target_column: str,
    *,
    test_size: float = 0.2,
    random_state: int | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Prepare features and target, then split them into training and test sets."""
    raise NotImplementedError("Data validation and splitting are pending implementation.")
