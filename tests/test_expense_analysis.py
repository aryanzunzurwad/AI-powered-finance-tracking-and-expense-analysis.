
from src.features.expense_analysis import (
    analyze_expenses,
    detect_recurring_payments,
    detect_missing_recurring_payments,
    generate_recurring_payment_health_report,
    generate_recurring_payment_summary,
    analyze_month_over_month_expenses,
)


def test_analyze_expenses():
    result = analyze_expenses()

    assert not result.empty
    assert result.sum() > 0


def test_detect_recurring_payments():
    result = detect_recurring_payments()

    assert not result.empty
    assert "Description" in result.columns
    assert "Average_Amount" in result.columns
    assert "Average_Gap_Days" in result.columns


def test_detect_missing_recurring_payments():
    result = detect_missing_recurring_payments()

    assert not result.empty
    assert "Missing_Month_Count" in result.columns
    assert "Missing_Months" in result.columns


def test_recurring_payment_health_report():
    result = generate_recurring_payment_health_report()

    assert len(result) == 8
    assert "Missing_Months" in result.columns
    assert "Amount_Variation" in result.columns
    assert "Payment_Status" in result.columns


def test_recurring_payment_summary():
    result = generate_recurring_payment_summary()

    assert result["recurring_payment_count"] == 8
    assert result["estimated_monthly_total"] == 1526.60
    assert not result["payments"].empty


def test_analyze_month_over_month_expenses():
    result = analyze_month_over_month_expenses()

    assert not result.empty
    assert "Total_Expenses" in result.columns
    assert "Previous_Month_Expenses" in result.columns
    assert "Expense_Change" in result.columns
    assert "Expense_Change_Percentage" in result.columns
    assert "Expense_Trend" in result.columns

    assert result.iloc[0]["Expense_Trend"] == "First Month"

    assert set(result["Expense_Trend"]).issubset({
        "First Month",
        "Increased",
        "Decreased",
        "No Change"
    })
