
from pathlib import Path
import pandas as pd

from src.data.reviewed_category_audit import (
    generate_reviewed_audit,
    REVIEW_DECISIONS
)


def test_reviewed_audit_has_seven_merchants():
    report = generate_reviewed_audit()

    assert report["Description"].nunique() == 7


def test_reviewed_audit_has_fifteen_rows():
    report = generate_reviewed_audit()

    assert len(report) == 15


def test_all_records_need_review():
    report = generate_reviewed_audit()

    assert report["Review_Status"].eq("Needs Review").all()


def test_all_expected_merchants_are_present():
    report = generate_reviewed_audit()

    expected = set(REVIEW_DECISIONS.keys())
    actual = set(report["Description"].unique())

    assert actual == expected


def test_required_columns_exist():
    report = generate_reviewed_audit()

    expected_columns = {
        "Description",
        "Existing_Category",
        "Transaction_Count",
        "Suggested_Category",
        "Review_Status",
        "Review_Notes"
    }

    assert expected_columns.issubset(report.columns)


def test_original_dataset_is_not_modified():
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "raw" / "transactions.xlsx"

    before = pd.read_excel(data_path)

    generate_reviewed_audit()

    after = pd.read_excel(data_path)

    pd.testing.assert_frame_equal(before, after)
