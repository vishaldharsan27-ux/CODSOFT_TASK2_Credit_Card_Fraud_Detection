# Credit Card Fraud Detection

## Project Overview

A machine learning project that identifies potentially fraudulent credit card transactions using supervised classification.

The project addresses a highly imbalanced classification problem, where fraudulent transactions represent only **0.1727%** of the original dataset.

## Dataset

- **Source:** [Kaggle – Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Original records:** 284,807 transactions
- **Features:** 30 input features
- **Target:** `Class`
  - `0` – Legitimate transaction
  - `1` – Fraudulent transaction
- **Missing values:** 0

The dataset is not included in this repository. Download it from Kaggle and place it in `data/raw/`.

## Methodology

1. Data exploration and statistical analysis.
2. Duplicate removal and data preprocessing.
3. Stratified train-test splitting.
4. Feature scaling for `Time` and `Amount`.
5. Model development and comparison:
   - Logistic Regression
   - Random Forest
   - XGBoost
6. Model evaluation using precision, recall, F1-score, ROC-AUC, PR-AUC and confusion matrices.
7. Decision threshold selection to improve fraud detection.
8. Final model training and serialization.

## Model Evaluation

The evaluated XGBoost candidate achieved the following results on the held-out test set at a decision threshold of `0.6274`:

| Metric | Result |
|---|---:|
| Precision | ~0.91 |
| Recall | ~0.78 |
| F1-score | ~0.84 |
| PR-AUC | 0.8187 |

**Confusion Matrix**

| | Predicted Legitimate | Predicted Fraud |
|---|---:|---:|
| Actual Legitimate | 56,644 | 7 |
| Actual Fraud | 21 | 74 |

The model detected 74 out of 95 fraudulent transactions in the test set.

The final saved model was subsequently retrained using the complete training split. The reported test metrics belong to the earlier evaluated candidate, not a separate evaluation of that final refitted model.

## Technology Stack

- Python
- NumPy and pandas
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost
- Imbalanced-learn
- Jupyter Notebook
- Joblib

## Project Structure

```text
Credit_Card_Fraud_Detection/
├── artifacts/
│   ├── models/
│   └── outputs/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── credit_card_fraud_detection.ipynb
├── reports/
│   └── figures/
├── src/
│   └── credit_card_fraud_detection/
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository and navigate to the project directory.

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Execution

Open the Jupyter notebook:

```bash
jupyter notebook notebooks/credit_card_fraud_detection.ipynb
```

Run the notebook cells in order after downloading and placing the dataset in the expected location.

## Model Artifacts

The trained model and decision threshold are saved using Joblib.

- `best_model.joblib`
- `decision_threshold.joblib`

## Limitations

- The dataset is historical and does not represent every real-world transaction pattern.
- Fraud detection involves a trade-off between detecting more fraudulent transactions and generating false alarms.
- Model performance on historical test data does not guarantee performance on future transactions.

## Author

Developed as part of the CodSoft Machine Learning Internship.
