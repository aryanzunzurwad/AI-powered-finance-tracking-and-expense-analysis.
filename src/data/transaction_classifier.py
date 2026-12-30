
from src.data.load_data import load_transactions


def classify_transactions():
    """Classify transactions into Income, Expense, and Transfer."""

    df = load_transactions()

    # Normalize category values
    df["Category"] = (
        df["Category"]
        .astype("string")
        .str.strip()
    )

    # Normalize transaction types
    df["Transaction Type"] = (
        df["Transaction Type"]
        .str.lower()
        .str.strip()
    )

    # Normalize category comparison
    normalized_categories = df["Category"].str.lower()

    df["Financial Type"] = "Other"

    # Identify income
    df.loc[
        normalized_categories == "paycheck",
        "Financial Type"
    ] = "Income"

    # Identify transfers
    df.loc[
        normalized_categories == "credit card payment",
        "Financial Type"
    ] = "Transfer"

    # Identify expenses
    df.loc[
        (df["Transaction Type"] == "debit") &
        (normalized_categories != "credit card payment"),
        "Financial Type"
    ] = "Expense"

    return df


if __name__ == "__main__":
    df = classify_transactions()

    print("FINANCIAL CLASSIFICATION")
    print("-" * 35)

    print(df["Financial Type"].value_counts())

    print("\nTotal amount by financial type:")

    print(
        df.groupby("Financial Type")["Amount"].sum()
    )

    print("\nTransaction count by category:")

    print(
        df.groupby(["Category", "Financial Type"]).size()
    )
