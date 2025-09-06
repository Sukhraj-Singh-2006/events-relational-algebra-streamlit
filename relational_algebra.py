import pandas as pd
from typing import Union

def selection_greater_than(df: pd.DataFrame, column: str, threshold: Union[int, float]) -> pd.DataFrame:
    """Return rows where df[column] > threshold. This is the σ (selection) operator."""
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not in DataFrame")
    try:
        mask = pd.to_numeric(df[column], errors='coerce') > float(threshold)
    except Exception:
        mask = df[column] > threshold
    return df[mask].reset_index(drop=True)