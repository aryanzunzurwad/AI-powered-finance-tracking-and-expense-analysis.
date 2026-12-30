
import pandas as pd

from src.data.transaction_classifier import classify_transactions


def test_classifier_returns_dataframe():
    df = classify_transactions()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_financial_type_column_exists():
    df = classify_transactions()

    assert "Financial Type" in df.columns


def test_paychecks_are_income():
    df = classify_transactions()

    paycheck_rows = df[
        df["Category"].str.lower() == "paycheck"
    ]

    assert not paycheck_rows.empty
    assert paycheck_rows["Financial Type"].eq("Income").all()


def test_credit_card_payments_are_transfers():
    df = classify_transactions()

    card_rows = df[
        df["Category"].str.lower() == "credit card payment"
    ]

    assert not card_rows.empty
    assert card_rows["Financial Type"].eq("Transfer").all()


def test_debit_transactions_are_expenses_except_card_payments():
    df = classify_transactions()

    expense_rows = df[
        (df["Transaction Type"] == "debit") &
        (df["Category"].str.lower() != "credit card payment")
    ]

    assert not expense_rows.empty
    assert expense_rows["Financial Type"].eq("Expense").all()


def test_no_unexpected_financial_types():
    df = classify_transactions()

    valid_types = {"Income", "Expense", "Transfer", "Other"}

    assert set(df["Financial Type"].unique()).issubset(valid_types)


def test_expected_transaction_counts():
    df = classify_transactions()

    counts = df["Financial Type"].value_counts().to_dict()

    assert counts.get("Income", 0) == 46
    assert counts.get("Expense", 0) == 617
    assert counts.get("Transfer", 0) == 143

