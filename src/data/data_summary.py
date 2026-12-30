
from src.data.transaction_classifier import classify_transactions


def generate_financial_summary():
    """Generate overall financial summary from transactions."""

    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"]
    income = df[df["Financial Type"] == "Income"]
    transfers = df[df["Financial Type"] == "Transfer"]

    total_income = income["Amount"].sum()
    total_expenses = expenses["Amount"].sum()

    net_cash_flow = total_income - total_expenses

    savings_rate = (
        (net_cash_flow / total_income) * 100
        if total_income > 0 else 0.0
    )

    summary = {
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "net_cash_flow": round(net_cash_flow, 2),
        "savings_rate": round(savings_rate, 2),
        "total_transactions": len(df),
        "income_transactions": len(income),
        "expense_transactions": len(expenses),
        "transfer_transactions": len(transfers),
        "total_transfers": round(transfers["Amount"].sum(), 2)
    }

    return summary


if __name__ == "__main__":
    summary = generate_financial_summary()

    print("FINANCIAL SUMMARY")
    print("-" * 40)

    for key, value in summary.items():
        if isinstance(value, (int, float)):
            print(f"{key}: {value:,.2f}")
        else:
            print(f"{key}: {value}")
