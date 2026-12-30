
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "transactions.xlsx"
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_PATH = REPORT_DIR / "category_audit.csv"


def generate_category_audit():

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH)

    required_columns = {"Description", "Category"}

    if not required_columns.issubset(df.columns):
        raise ValueError("Required columns are missing.")

    df = df.dropna(subset=["Description", "Category"]).copy()

    df["Description"] = df["Description"].astype(str).str.strip()
    df["Category"] = df["Category"].astype(str).str.strip()

    category_counts = (
        df.groupby(["Description", "Category"])
        .size()
        .reset_index(name="category_count")
    )

    conflicts = (
        category_counts.groupby("Description")["Category"]
        .nunique()
    )

    conflicting_descriptions = conflicts[conflicts > 1].index

    audit = category_counts[
        category_counts["Description"].isin(conflicting_descriptions)
    ].copy()

    if audit.empty:
        print("No category inconsistencies found.")
        return audit

    totals = audit.groupby("Description")["category_count"].sum()
    audit["total_transactions"] = audit["Description"].map(totals)

    majority = audit.groupby("Description")["category_count"].transform("max")

    audit["is_majority_category"] = audit["category_count"] == majority

    majority_options = (
        audit[audit["is_majority_category"]]
        .groupby("Description")["Category"]
        .agg(list)
    )

    audit["suggested_category"] = audit["Description"].map(
        majority_options
    )

    audit["suggested_category"] = audit["suggested_category"].apply(
        lambda categories: (
            categories[0] if len(categories) == 1 else "REVIEW - TIE"
        )
    )

    audit = audit.sort_values(
        ["Description", "category_count"],
        ascending=[True, False]
    )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    audit.to_csv(REPORT_PATH, index=False)

    print("Category Audit Completed!")
    print(f"Conflicting descriptions: {len(conflicting_descriptions)}")
    print(f"Report saved at: {REPORT_PATH}")
    print("\nAudit Results:")
    print(audit.to_string(index=False))

    return audit


if __name__ == "__main__":
    generate_category_audit()
