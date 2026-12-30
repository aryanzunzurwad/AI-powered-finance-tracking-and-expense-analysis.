
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "transactions.xlsx"

REQUIRED_COLUMNS = [
    "Date",
    "Description",
    "Amount",
    "Transaction Type",
    "Category",
    "Account Name",
    "Month"
]


def load_transactions():
    """Load, clean, and validate transaction data."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_excel(DATA_PATH)

    if df.empty:
        raise ValueError("Dataset is empty.")

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Clean text columns
    text_columns = [
        "Description",
        "Transaction Type",
        "Category",
        "Account Name",
        "Month"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Normalize transaction types
    df["Transaction Type"] = (
        df["Transaction Type"].str.lower()
    )

    # Convert date and amount
    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    # Validate missing or invalid values
    invalid_rows = df[REQUIRED_COLUMNS].isnull().any(axis=1)

    if invalid_rows.any():
        raise ValueError(
            f"Dataset contains {invalid_rows.sum()} rows "
            "with missing or invalid required values."
        )

    # Validate transaction types
    valid_types = {"debit", "credit"}

    actual_types = set(
        df["Transaction Type"].unique()
    )

    invalid_types = actual_types - valid_types

    if invalid_types:
        raise ValueError(
            f"Invalid transaction types found: {invalid_types}"
        )

    return df


if __name__ == "__main__":
    df = load_transactions()

    print("Data validation successful!")
    print("Dataset shape:", df.shape)
    print("Missing values:", df.isnull().sum().sum())
    print(
        "Transaction types:",
        df["Transaction Type"].unique()
    )
