"""
Data Loader Utilities

Supports human multi-armed bandit datasets where
arm choices are encoded across multiple columns.
"""

from pathlib import Path
import pandas as pd


def _load_tabular(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"Data file not found: {file_path}")

    if file_path.suffix == ".csv":
        return pd.read_csv(file_path)
    elif file_path.suffix == ".tsv":
        return pd.read_csv(file_path, sep="\t")
    elif file_path.suffix in [".xls", ".xlsx"]:
        return pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format")


def load_human_bandit(file_path: Path) -> pd.DataFrame:
    """
    Load and standardize human bandit data.

    Handles datasets where:
    - Each arm is represented as a separate column
    - The chosen arm is inferred from non-zero / max value
    """

    df = _load_tabular(file_path)

    # Identify subject and trial columns
    subject_col = next(c for c in df.columns if "sub" in c.lower())
    trial_col = next(c for c in df.columns if "trial" in c.lower())

    # Identify arm columns (numeric, not subject/trial)
    arm_columns = [
        c for c in df.columns
        if c not in {subject_col, trial_col}
        and pd.api.types.is_numeric_dtype(df[c])
    ]

    if len(arm_columns) < 2:
        raise ValueError("Could not identify multiple arm columns")

    # Infer chosen arm as column with max value
    df["arm"] = df[arm_columns].idxmax(axis=1)

    # Infer reward as max value (typical in bandit datasets)
    df["reward"] = df[arm_columns].max(axis=1)

    standardized = df[[subject_col, trial_col, "arm", "reward"]].copy()
    standardized.columns = ["subject_id", "trial", "arm", "reward"]

    return standardized
