
from src.data.data_summary import generate_financial_summary


def test_summary_returns_dictionary():
    summary = generate_financial_summary()

    assert isinstance(summary, dict)


def test_required_summary_keys_exist():
    summary = generate_financial_summary()

    expected_keys = {
        "total_income",
        "total_expenses",
        "net_cash_flow",
        "savings_rate",
        "total_transactions",
        "income_transactions",
        "expense_transactions",
        "transfer_transactions",
        "total_transfers"
    }

    assert expected_keys.issubset(summary.keys())


def test_total_income():
    summary = generate_financial_summary()

    assert summary["total_income"] == 93750.00


def test_total_expenses():
    summary = generate_financial_summary()

    assert summary["total_expenses"] == 63042.42


def test_net_cash_flow():
    summary = generate_financial_summary()

    assert summary["net_cash_flow"] == 30707.58


def test_savings_rate():
    summary = generate_financial_summary()

    assert summary["savings_rate"] == 32.75


def test_transaction_counts():
    summary = generate_financial_summary()

    assert summary["total_transactions"] == 806
    assert summary["income_transactions"] == 46
    assert summary["expense_transactions"] == 617
    assert summary["transfer_transactions"] == 143


def test_total_transfers():
    summary = generate_financial_summary()

    assert summary["total_transfers"] == 63561.12
