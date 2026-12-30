
from pathlib import Path
import pickle

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    confusion_matrix,
)


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "transactions.xlsx"
MODEL_DIR = PROJECT_ROOT / "models"

MODEL_PATH = MODEL_DIR / "finance_model.pkl"
VECTORIZER_PATH = MODEL_DIR / "vectorizer.pkl"


def train_model():
    """Train, evaluate, and save the transaction classification model."""

    # 1. Load dataset
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH)

    required_columns = ["Description", "Category"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # 2. Clean dataset
    df = df.dropna(subset=required_columns).copy()

    df["Description"] = df["Description"].astype(str).str.strip()
    df["Category"] = df["Category"].astype(str).str.strip()

    df = df[
        (df["Description"] != "") &
        (df["Category"] != "")
    ]

    if len(df) < 2:
        raise ValueError("Not enough valid records to train the model.")

    print("Dataset loaded successfully!")
    print("Total records:", len(df))

    print("\nCategory distribution:")
    print(df["Category"].value_counts())

    X = df["Description"]
    y = df["Category"]

    # 3. Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("\nTraining rows:", len(X_train))
    print("Testing rows:", len(X_test))

    # 4. Convert text into numerical features
    vectorizer = TfidfVectorizer(
        lowercase=True,
        strip_accents="unicode",
        ngram_range=(1, 2),
        min_df=1
    )

    X_train_vector = vectorizer.fit_transform(X_train)
    X_test_vector = vectorizer.transform(X_test)

    # 5. Train classification model
    model = MultinomialNB(alpha=1.0)
    model.fit(X_train_vector, y_train)

    print("\nModel trained successfully!")

        # 6. Evaluate model
    predictions = model.predict(X_test_vector)

    accuracy = accuracy_score(y_test, predictions)

    macro_f1 = f1_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    weighted_f1 = f1_score(
        y_test,
        predictions,
        average="weighted",
        zero_division=0
    )

    print("\nModel Evaluation")
    print("-------------------------")
    print(f"Accuracy:     {accuracy:.2%}")
    print(f"Macro F1:     {macro_f1:.2%}")
    print(f"Weighted F1:  {weighted_f1:.2%}")

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=sorted(y.unique()),
            zero_division=0
        )
    )

    # 7. Confusion Matrix
    labels = sorted(y.unique())

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=labels
    )

    confusion_df = pd.DataFrame(
        matrix,
        index=labels,
        columns=labels
    )

    print("\nConfusion Matrix:")
    print(confusion_df.to_string())

    # 8. Misclassified Transactions
    results_df = pd.DataFrame({
        "Description": X_test.values,
        "Actual Category": y_test.values,
        "Predicted Category": predictions
    })

    misclassified = results_df[
        results_df["Actual Category"] !=
        results_df["Predicted Category"]
    ]

    print("\nMisclassified Transactions:")
    print("-------------------------")

    if misclassified.empty:
        print("No misclassified transactions!")
    else:
        print(misclassified.to_string(index=False))

    print("\nTotal incorrect predictions:", len(misclassified))
    print("Total correct predictions:", len(results_df) - len(misclassified))
    # 7. Test sample transaction
    sample_transaction = ["netflix subscription"]

    sample_vector = vectorizer.transform(sample_transaction)
    sample_prediction = model.predict(sample_vector)

    print("\nSample transaction:", sample_transaction[0])
    print("Predicted category:", sample_prediction[0])

    # 8. Save model artifacts
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model, file)

    with open(VECTORIZER_PATH, "wb") as file:
        pickle.dump(vectorizer, file)

    print("\nModel and vectorizer saved successfully!")
    print("Model path:", MODEL_PATH)
    print("Vectorizer path:", VECTORIZER_PATH)


if __name__ == "__main__":
    train_model()
