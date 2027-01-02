
import streamlit as st
import pandas as pd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.load_data import load_transactions
from src.data.transaction_classifier import classify_transactions
from src.data.data_summary import generate_financial_summary

from src.prediction.predict import predict_category

from src.features.expense_analysis import (
    analyze_expenses,
    analyze_monthly_expenses,
    analyze_month_over_month_expenses,
    detect_large_expenses,
    generate_recurring_payment_health_report,
    generate_recurring_payment_summary,
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Personal Finance Advisor",
    page_icon="💰",
    layout="wide"
)

st.title("AI Personal Finance Advisor")
st.caption("Personal Finance Analytics & Transaction Intelligence")


# --------------------------------------------------
# LOAD FINANCIAL DATA
# --------------------------------------------------

@st.cache_data
def load_financial_data():
    return load_transactions()


@st.cache_data
def load_classified_data():
    return classify_transactions()


try:
    df = load_financial_data()
    classified_df = load_classified_data()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Finance Advisor")
st.sidebar.info("Transaction Analytics Dashboard")

selected_page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "Expense Analysis",
        "Recurring Payments",
        "Monthly Trends",
        "Transaction Prediction"
    ]
)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if selected_page == "Dashboard":

    st.header("Financial Overview")

    summary = generate_financial_summary()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Income",
        f'{summary["total_income"]:,.2f}'
    )

    col2.metric(
        "Total Expenses",
        f'{summary["total_expenses"]:,.2f}'
    )

    col3.metric(
        "Net Cash Flow",
        f'{summary["net_cash_flow"]:,.2f}'
    )

    st.divider()

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Savings Rate",
        f'{summary["savings_rate"]:.2f}%'
    )

    col5.metric(
        "Income Transactions",
        summary["income_transactions"]
    )

    col6.metric(
        "Expense Transactions",
        summary["expense_transactions"]
    )

    st.caption(
        "Savings rate is calculated from recorded net cash flow "
        "divided by recorded income."
    )

    st.divider()

    st.subheader("Expense Distribution")

    category_spending = analyze_expenses()

    st.bar_chart(category_spending)

    st.subheader("Recent Transactions")

    st.dataframe(
        classified_df[
            [
                "Date",
                "Description",
                "Category",
                "Amount",
                "Financial Type"
            ]
        ].sort_values(
            "Date",
            ascending=False
        ).head(10),
        use_container_width=True
    )


# --------------------------------------------------
# EXPENSE ANALYSIS
# --------------------------------------------------

elif selected_page == "Expense Analysis":

    st.header("Expense Analysis")

    category_spending = analyze_expenses()

    st.subheader("Spending by Category")

    st.bar_chart(category_spending)

    st.subheader("Largest Expenses")

    threshold = st.number_input(
        "Minimum expense amount",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )

    large_expenses = detect_large_expenses(
        threshold=threshold
    )

    if not large_expenses.empty:

        st.dataframe(
            large_expenses,
            use_container_width=True
        )

    else:

        st.info("No large expenses detected.")


# --------------------------------------------------
# RECURRING PAYMENTS
# --------------------------------------------------

elif selected_page == "Recurring Payments":

    st.header("Recurring Payment Analysis")

    recurring_summary = generate_recurring_payment_summary()

    col1, col2 = st.columns(2)

    col1.metric(
        "Recurring Payments",
        recurring_summary["recurring_payment_count"]
    )

    col2.metric(
        "Estimated Monthly Total",
        f'{recurring_summary["estimated_monthly_total"]:,.2f}'
    )

    st.subheader("Recurring Payment Health Report")

    health_report = generate_recurring_payment_health_report()

    st.dataframe(
        health_report,
        use_container_width=True
    )

    st.caption(
        "Payment status is based on transaction records in the dataset. "
        "A detected gap does not confirm a missed bill."
    )


# --------------------------------------------------
# MONTHLY TRENDS
# --------------------------------------------------

elif selected_page == "Monthly Trends":

    st.header("Monthly Expense Trends")

    monthly_expenses = analyze_monthly_expenses()

    st.subheader("Monthly Expenses")

    st.line_chart(monthly_expenses)

    st.subheader("Month-over-Month Analysis")

    monthly_analysis = analyze_month_over_month_expenses()

    st.dataframe(
        monthly_analysis,
        use_container_width=True
    )


# --------------------------------------------------
# TRANSACTION PREDICTION
# --------------------------------------------------

elif selected_page == "Transaction Prediction":

    st.header("AI Transaction Category Prediction")

    st.write(
        "Enter a transaction description to predict its category."
    )

    transaction = st.text_input(
        "Transaction Description",
        placeholder="Example: Netflix monthly subscription"
    )

    if st.button("Predict Category", type="primary"):

        if not transaction.strip():

            st.warning(
                "Please enter a transaction description."
            )

        else:

            try:

                result = predict_category(transaction)

                st.success(
                    f'Predicted Category: {result["category"]}'
                )

                st.metric(
                    "Prediction Confidence",
                    f'{result["confidence"]:.2f}%'
                )

                st.caption(
                    "Confidence represents the model's predicted "
                    "probability, not guaranteed accuracy."
                )

            except Exception as error:

                st.error(
                    f"Prediction failed: {error}"
                )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI Personal Finance Advisor | "
    "Built with Python, Streamlit, Pandas and Scikit-learn"
)
