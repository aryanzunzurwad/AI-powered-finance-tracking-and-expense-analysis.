
import pandas as pd
import pytest

from src.data.load_data import load_transactions, REQUIRED_COLUMNS


def test_load_transactions_returns_dataframe():
    df = load_transactions()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_required_columns_exist():
    df = load_transactions()

    assert all(column in df.columns for column in REQUIRED_COLUMNS)


def test_no_missing_values():
    df = load_transactions()

    assert not df[REQUIRED_COLUMNS].isnull().any().any()


def test_transaction_types_are_valid():
    df = load_transactions()

    assert set(df["Transaction Type"].unique()).issubset(
        {"debit", "credit"}
    )


def test_amount_is_numeric():
    df = load_transactions()

    assert pd.api.types.is_numeric_dtype(df["Amount"])


def test_date_is_datetime():
    df = load_transactions()

    assert pd.api.types.is_datetime64_any_dtype(df["Date"])


def test_text_columns_are_trimmed():
    df = load_transactions()

    text_columns = [
        "Description",
        "Transaction Type",
        "Category",
        "Account Name",
        "Month"
    ]

    for column in text_columns:
        assert df[column].equals(df[column].str.strip())
