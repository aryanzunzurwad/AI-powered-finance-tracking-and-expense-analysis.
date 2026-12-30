# AI-Powered Personal Finance Advisor

An end-to-end Python application that analyzes financial transactions, identifies spending patterns, detects recurring payments, and predicts transaction categories using Machine Learning.

## Project Overview

The AI-Powered Personal Finance Advisor combines transaction classification and financial analytics in an interactive Streamlit dashboard.

It helps users understand their spending behavior through expense analysis, recurring payment monitoring, monthly trends, and automated transaction category prediction.

## Key Features

- **Financial Overview:** Summarizes total income, expenses, and net cash flow based on classified transactions.
- **Expense Analysis:** Analyzes spending across different categories and identifies large expenses.
- **Recurring Payment Detection:** Identifies potentially recurring payments using transaction frequency and amount consistency.
- **Payment Health Monitoring:** Highlights gaps in recorded recurring payment transactions.
- **Monthly Expense Trends:** Tracks monthly spending and month-over-month changes.
- **AI Transaction Prediction:** Predicts transaction categories from descriptions using TF-IDF and Multinomial Naive Bayes.

## Machine Learning

The transaction classification model uses:

- TF-IDF Vectorization for converting transaction descriptions into numerical features.
- Multinomial Naive Bayes for predicting transaction categories.
- Train-test split for model evaluation.

**Model Accuracy:** 91.98% on the held-out test dataset.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Plotly
- Pytest
- Pickle

## Project Structure

```text
personal-finance-advisor/
│
├── app/
│   └── app.py
│
├── data/
│   └── raw/
│       └── transactions.xlsx
│
├── models/
│   ├── finance_model.pkl
│   └── vectorizer.pkl
│
├── src/
│   ├── data/
│   │   ├── load_data.py
│   │   ├── data_summary.py
│   │   └── transaction_classifier.py
│   │
│   ├── features/
│   │   └── expense_analysis.py
│   │
│   ├── prediction/
│   │   └── predict.py
│   │
│   └── training/
│       └── train_model.py
│
├── tests/
│   └── test_expense_analysis.py
│
├── requirements.txt
└── README.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd personal-finance-advisor_proj
```

**2. Install dependencies**

```bash
python3 -m pip install -r requirements.txt
```

**3. Run the Streamlit application**

```bash
streamlit run app/app.py
```

## Train the Machine Learning Model

To retrain the transaction classification model:

```bash
python3 -m src.training.train_model
```

The trained model and vectorizer are saved inside the `models/` directory.

## Run Tests

```bash
python3 -m pytest -v
```

## Dataset

The project uses a transaction dataset containing transaction dates, descriptions, amounts, transaction types, categories, and account names.

The dataset contains 806 transaction records and is used for developing and evaluating the analytics and classification features.

## Important Notes

- Recurring payment detection is based on historical transaction patterns. A detected gap does not necessarily mean a bill was missed.
- Net cash flow is calculated from classified income and expenses; transfers are excluded.
- Model accuracy reflects the current dataset and test split. It does not guarantee the same performance on unseen real-world data.

## Author

**Aryan Zunzurwad**

AI-Powered Personal Finance Advisor | Python | Machine Learning | Data Analytics