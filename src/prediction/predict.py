
from pathlib import Path
import pickle


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "models" / "finance_model.pkl"
VECTORIZER_PATH = PROJECT_ROOT / "models" / "vectorizer.pkl"


def load_model():
    """Load the trained model and vectorizer."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}. "
            "Please train the model first."
        )

    if not VECTORIZER_PATH.exists():
        raise FileNotFoundError(
            f"Vectorizer file not found: {VECTORIZER_PATH}. "
            "Please train the model first."
        )

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    with open(VECTORIZER_PATH, "rb") as file:
        vectorizer = pickle.load(file)

    return model, vectorizer


def predict_category(transaction):
    """Predict the category and confidence of a transaction."""

    if not isinstance(transaction, str) or not transaction.strip():
        raise ValueError("Please enter a valid transaction description.")

    model, vectorizer = load_model()

    transaction_vector = vectorizer.transform([transaction.strip()])

    prediction = model.predict(transaction_vector)[0]

    probabilities = model.predict_proba(transaction_vector)[0]
    confidence = max(probabilities) * 100

    return {
        "transaction": transaction,
        "category": str(prediction),
        "confidence": round(float(confidence), 2)
    }


if __name__ == "__main__":

    sample_transaction = "Amazon Order"

    result = predict_category(sample_transaction)

    print("\nTransaction Prediction")
    print("-------------------------")
    print("Transaction:", result["transaction"])
    print("Predicted Category:", result["category"])
    print("Confidence:", f'{result["confidence"]:.2f}%')
