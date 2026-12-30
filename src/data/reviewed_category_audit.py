
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "transactions.xlsx"
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_PATH = REPORT_DIR / "reviewed_category_audit.csv"


# Manual review decisions based on our inspection
REVIEW_DECISIONS = {
    "American Tavern": {
        "status": "Needs Review",
        "suggested_category": "Restaurants",
        "notes": "22 Restaurants, 1 Alcohol & Bars, 1 Food & Dining. Verify unusual records."
    },
    "Brewing Company": {
        "status": "Needs Review",
        "suggested_category": "Alcohol & Bars",
        "notes": "22 Alcohol & Bars, 1 Restaurants. Verify the Restaurants record."
    },
    "Movie Theater": {
        "status": "Needs Review",
        "suggested_category": "Movies & Dvds",
        "notes": "4 Movies & Dvds, 1 Entertainment. Verify the Entertainment record."
    },
    "Netflix": {
        "status": "Needs Review",
        "suggested_category": "REVIEW - TIME-BASED CHANGE",
        "notes": "2018 uses Movies & Dvds; 2019 uses Television."
    },
    "Pizza Place": {
        "status": "Needs Review",
        "suggested_category": "Fast Food",
        "notes": "6 Fast Food, 1 Restaurants. Verify the Restaurants record."
    },
    "Seafood Restaurant": {
        "status": "Needs Review",
        "suggested_category": "REVIEW - TIE",
        "notes": "1 Food & Dining and 1 Restaurants. No majority category."
    },
    "Starbucks": {
        "status": "Needs Review",
        "suggested_category": "Coffee Shops",
        "notes": "31 Coffee Shops, 1 Fast Food. Verify the Fast Food record."
    }
}


def generate_reviewed_audit():

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH)

    required_columns = {"Description", "Category"}

    if not required_columns.issubset(df.columns):
        raise ValueError("Required columns are missing.")

    df["Description"] = df["Description"].astype("string").str.strip()
    df["Category"] = df["Category"].astype("string").str.strip()

    rows = []

    for merchant, decision in REVIEW_DECISIONS.items():

        merchant_data = df[df["Description"] == merchant]

        category_counts = merchant_data["Category"].value_counts()

        for category, count in category_counts.items():

            rows.append({
                "Description": merchant,
                "Existing_Category": category,
                "Transaction_Count": int(count),
                "Suggested_Category": decision["suggested_category"],
                "Review_Status": decision["status"],
                "Review_Notes": decision["notes"]
            })

    report = pd.DataFrame(rows)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report.to_csv(REPORT_PATH, index=False)

    print("Reviewed Category Audit Completed!")
    print(f"Merchants reviewed: {len(REVIEW_DECISIONS)}")
    print(f"Report saved at: {REPORT_PATH}")
    print("\nFinal Report:")
    print(report.to_string(index=False))

    return report


if __name__ == "__main__":
    generate_reviewed_audit()
