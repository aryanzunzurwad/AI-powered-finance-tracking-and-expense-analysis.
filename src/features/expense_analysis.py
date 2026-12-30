
import pandas as pd
from src.data.transaction_classifier import classify_transactions


def analyze_expenses():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    category_summary = (
        expenses.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    return category_summary


def analyze_monthly_expenses():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    expenses["Month"] = expenses["Date"].dt.to_period("M").astype(str)

    monthly_summary = (
        expenses.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    return monthly_summary


def analyze_month_over_month_expenses():
    monthly_expenses = analyze_monthly_expenses()

    monthly_analysis = monthly_expenses.to_frame(
        name="Total_Expenses"
    )

    monthly_analysis["Previous_Month_Expenses"] = (
        monthly_analysis["Total_Expenses"].shift(1)
    )

    monthly_analysis["Expense_Change"] = (
        monthly_analysis["Total_Expenses"]
        - monthly_analysis["Previous_Month_Expenses"]
    )

    previous = monthly_analysis["Previous_Month_Expenses"]

    monthly_analysis["Expense_Change_Percentage"] = (
        monthly_analysis["Expense_Change"]
        .div(previous.where(previous != 0))
        .mul(100)
        .round(2)
    )

    monthly_analysis["Expense_Trend"] = "No Change"

    monthly_analysis.loc[
        monthly_analysis["Expense_Change"] > 0,
        "Expense_Trend"
    ] = "Increased"

    monthly_analysis.loc[
        monthly_analysis["Expense_Change"] < 0,
        "Expense_Trend"
    ] = "Decreased"

    if not monthly_analysis.empty:
        monthly_analysis.iloc[
            0,
            monthly_analysis.columns.get_loc("Expense_Trend")
        ] = "First Month"

    return monthly_analysis


def analyze_monthly_recurring_expenses():
    df = classify_transactions()

    recurring = detect_recurring_payments()

    if recurring.empty:
        return pd.Series(dtype=float)

    recurring_merchants = recurring["Description"].tolist()

    expenses = df[
        (df["Financial Type"] == "Expense") &
        (df["Description"].isin(recurring_merchants))
    ].copy()

    expenses["Month"] = expenses["Date"].dt.to_period("M").astype(str)

    monthly_summary = (
        expenses.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    return monthly_summary


def detect_large_expenses(threshold=1000):
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    large_expenses = expenses[
        expenses["Amount"] >= threshold
    ]

    return large_expenses[
        ["Date", "Description", "Category", "Amount"]
    ].sort_values("Amount", ascending=False)


def analyze_recurring_expenses():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    recurring = (
        expenses.groupby("Category")
        .agg(
            transaction_count=("Amount", "count"),
            average_amount=("Amount", "mean"),
            total_amount=("Amount", "sum")
        )
        .sort_values("transaction_count", ascending=False)
    )

    return recurring[recurring["transaction_count"] >= 3]


def detect_repeated_transactions():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    repeated = (
        expenses.groupby("Description")
        .agg(
            transaction_count=("Amount", "count"),
            average_amount=("Amount", "mean"),
            total_amount=("Amount", "sum"),
            first_date=("Date", "min"),
            last_date=("Date", "max")
        )
        .sort_values("transaction_count", ascending=False)
    )

    return repeated[repeated["transaction_count"] >= 3]


def analyze_payment_frequency():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    expenses = expenses.sort_values("Date")

    expenses["Days Between Payments"] = (
        expenses.groupby("Description")["Date"]
        .diff()
        .dt.days
    )

    frequency = (
        expenses.groupby("Description")
        ["Days Between Payments"]
        .agg(["count", "mean"])
        .dropna()
        .sort_values("mean")
    )

    return frequency


def detect_recurring_payments():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()
    expenses = expenses.sort_values("Date")

    results = []

    for description, group in expenses.groupby("Description"):

        dates = group["Date"].sort_values()
        amounts = group["Amount"]

        gaps = dates.diff().dt.days.dropna()

        if len(gaps) < 5:
            continue

        average_gap = gaps.mean()

        monthly_consistency = (
            gaps.between(25, 35).mean() * 100
        )

        average_amount = amounts.mean()
        amount_std = amounts.std()

        amount_variation = (
            amount_std / average_amount * 100
            if average_amount != 0 else float("inf")
        )

        if (
            25 <= average_gap <= 35
            and monthly_consistency >= 80
            and amount_variation <= 20
        ):
            results.append({
                "Description": description,
                "Payment_Count": len(group),
                "Average_Amount": round(average_amount, 2),
                "Average_Gap_Days": round(average_gap, 2),
                "Monthly_Consistency": round(monthly_consistency, 2),
                "Amount_Variation": round(amount_variation, 2)
            })

    return pd.DataFrame(results)


def analyze_recurring_amounts():
    df = classify_transactions()

    expenses = df[df["Financial Type"] == "Expense"].copy()

    amount_summary = (
        expenses.groupby("Description")["Amount"]
        .agg(["count", "mean", "std", "min", "max"])
        .round(2)
    )

    return amount_summary[amount_summary["count"] >= 5]


def generate_recurring_payment_summary():
    recurring = detect_recurring_payments()

    if recurring.empty:
        return {
            "recurring_payment_count": 0,
            "estimated_monthly_total": 0.0,
            "payments": recurring
        }

    payments = recurring[
        ["Description", "Average_Amount", "Average_Gap_Days"]
    ].sort_values("Average_Amount", ascending=False)

    return {
        "recurring_payment_count": len(payments),
        "estimated_monthly_total": round(
            payments["Average_Amount"].sum(), 2
        ),
        "payments": payments
    }


def detect_missing_recurring_payments():
    df = classify_transactions()
    recurring = detect_recurring_payments()

    columns = [
        "Description",
        "Missing_Month_Count",
        "Missing_Months"
    ]

    if recurring.empty:
        return pd.DataFrame(columns=columns)

    results = []

    for description in recurring["Description"]:
        merchant_expenses = df[
            (df["Description"] == description) &
            (df["Financial Type"] == "Expense")
        ].copy()

        if merchant_expenses.empty:
            continue

        actual_months = set(
            merchant_expenses["Date"].dt.to_period("M")
        )

        # Check only between the first and last observed payment.
        start_month = min(actual_months)
        end_month = max(actual_months)

        expected_months = set(
            pd.period_range(start_month, end_month, freq="M")
        )

        missing_months = sorted(
            expected_months - actual_months
        )

        results.append({
            "Description": description,
            "Missing_Month_Count": len(missing_months),
            "Missing_Months": [
                str(month) for month in missing_months
            ]
        })

    return pd.DataFrame(results, columns=columns)


def generate_recurring_payment_health_report():
    recurring = detect_recurring_payments()
    missing = detect_missing_recurring_payments()

    report = recurring.merge(
        missing,
        on="Description",
        how="left"
    )

    report["Missing_Month_Count"] = (
        report["Missing_Month_Count"].fillna(0).astype(int)
    )

    report["Missing_Months"] = report["Missing_Months"].apply(
        lambda x: x if isinstance(x, list) else []
    )

    report["Payment_Status"] = report[
        "Missing_Month_Count"
    ].apply(
        lambda count: "Consistent" if count == 0 else "Gap Detected"
    )

    return report.sort_values(
        "Average_Amount",
        ascending=False
    )


if __name__ == "__main__":
    print("EXPENSES BY CATEGORY")
    print("-" * 35)
    print(analyze_expenses())

    print("\nTOP 5 EXPENSE CATEGORIES")
    print(analyze_expenses().head(5))

    print("\nLARGE EXPENSES")
    print("-" * 35)
    print(detect_large_expenses().to_string(index=False))
