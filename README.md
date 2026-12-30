# Personal Finance Advisor

A Python project that I built to understand financial transactions, track expenses, and get useful insights from spending data. I also added a machine learning model that predicts transaction categories based on their descriptions.

## What This Project Does

I built this project to explore how Python and machine learning can be used for personal finance analysis.

The application has a Streamlit dashboard where users can:

- View total income, expenses, and net cash flow.
- Check where most of their money is being spent.
- Find transactions that may be recurring payments.
- Track monthly spending trends.
- Check possible gaps in recurring payments.
- Predict transaction categories using a trained ML model.

I also added a category audit feature to find merchants whose transactions have been assigned to different categories.

## Machine Learning

For transaction category prediction, I used:

- TF-IDF to convert transaction descriptions into numerical features.
- Multinomial Naive Bayes to predict the category.

**Model Results:**

| Metric | Score |
|---|---:|
| Accuracy | 91.98% |
| Macro F1 | 75.61% |
| Weighted F1 | 90.52% |

The model was trained on 806 transactions, using 644 records for training and 162 for testing.

## Tools & Libraries

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Plotly
- Pytest

## Project Structure

```text
├── app/
│   └── app.py
├── models/
│   ├── finance_model.pkl
│   └── vectorizer.pkl
├── src/
│   ├── data/
│   ├── features/
│   ├── prediction/
│   └── training/
├── tests/
├── requirements.txt
└── README.md
```

## How to Run

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-powered-finance-tracking-and-expense-analysis
```

**2. Install the required libraries**

```bash
python3 -m pip install -r requirements.txt
```

**3. Start the dashboard**

```bash
python3 -m streamlit run app/app.py
```

## Train the Model

If you want to train the model again, run:

```bash
python3 -m src.training.train_model
```

## Run Tests

```bash
python3 -m pytest -v
```

## Dataset

I used a dataset containing 806 financial transaction records. It includes transaction dates, descriptions, amounts, types, and categories.

The original Excel dataset is not included in this repository.

## A Few Things to Keep in Mind

- Recurring payments are identified from transaction patterns, so a missing transaction does not always mean a payment was missed.
- Transfers are excluded when calculating income and expenses.
- Model performance depends on the dataset and may change with different transactions.

## Author

**Aryan Zunzurwad**
