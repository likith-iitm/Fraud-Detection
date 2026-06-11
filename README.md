# IEEE-CIS Fraud Detection using Machine Learning

## Overview

This project focuses on detecting fraudulent financial transactions using machine learning techniques on the IEEE-CIS Fraud Detection dataset.

Fraud detection is a highly imbalanced classification problem where fraudulent transactions represent only a small percentage of all transactions. The goal is to accurately identify fraudulent activities while minimizing false positives.

The project covers the complete machine learning workflow including data preprocessing, memory optimization, feature engineering, model comparison, threshold tuning, explainability, and cross-validation.

---

## Dataset

Dataset: IEEE-CIS Fraud Detection ( Link- https://www.kaggle.com/competitions/ieee-fraud-detection/data)

The dataset contains:

* 590,540 transactions
* 430+ features
* Transaction information
* Identity information
* Device information
* Email information
* Engineered anonymous features

Target Variable:

* 0 → Legitimate Transaction
* 1 → Fraudulent Transaction

Class Distribution:

* Non-Fraud: 96.5%
* Fraud: 3.5%

Because of this severe class imbalance, accuracy alone is not a reliable evaluation metric.

---

## Understanding the Features

### Transaction Features

Examples:

* TransactionAmt
* TransactionDT
* ProductCD

These describe transaction amount, timing, and product categories.

### Card Features

Examples:

* card1
* card2
* card3
* card4
* card5
* card6

These represent payment card information.

### Identity Features

Examples:

* id_01
* id_12
* id_30
* id_33

These contain browser, operating system, and device-related information.

### D Features

Examples:

* D1
* D6
* D7
* D14

The exact meanings of these features were intentionally hidden by IEEE for privacy reasons.

Community analysis suggests that they represent time-based behavioral information.

### V Features

Examples:

* V1
* V70
* V201
* V258

These are anonymized engineered features.

The exact definitions are unknown, but they contain highly valuable fraud-related information and were among the most important predictors in this project.

---

## Why We Do Not Interpret Every V and D Feature

Unlike traditional datasets, many variables in the IEEE-CIS dataset are anonymized.

Instead of attempting to manually interpret unknown variables, the focus was placed on:

* Model performance
* Feature importance
* Fraud detection capability
* Cross-validation stability

This reflects real-world machine learning workflows where predictive performance is often more important than knowing the exact business meaning of every engineered feature.

---

## Memory Optimization

Initial memory usage:

* 2514 MB

Final memory usage:

* 944 MB

Techniques used:

* Integer downcasting
* Float downcasting
* Category conversion
* Removal of unnecessary memory overhead

Memory reduction achieved:

* Approximately 62%

---

## Missing Value Handling

The dataset contains a large number of missing values.

Steps performed:

1. Identified features with extremely high missing percentages.
2. Removed features with excessive missing values.
3. Retained potentially useful columns despite high sparsity.
4. Filled numerical missing values using median imputation.
5. Encoded categorical variables for model training.

---

## Feature Engineering

Additional features were created to improve model performance.

### TransactionAmt_log

Applied logarithmic transformation to reduce skewness in transaction amounts.

### Has_P_email

Indicates whether purchaser email information is available.

### Has_R_email

Indicates whether recipient email information is available.

### Has_DeviceInfo

Indicates whether device information exists.

---

## Models Evaluated

### Logistic Regression

Results:

* Accuracy: 82.6%
* Precision: 13.5%
* Recall: 73.4%
* F1 Score: 0.228

Observation:

High recall but excessive false positives.

---

### Random Forest

Results:

* Accuracy: 97.9%
* Precision: 95.0%
* Recall: 41.3%
* F1 Score: 0.576

Observation:

Very high precision but missed many fraudulent transactions.

---

### CatBoost

Results:

* Accuracy: 97.8%
* Precision: 92.4%
* Recall: 39.3%
* F1 Score: 0.551
* ROC-AUC: 0.908

Observation:

Performed reasonably well but was outperformed by XGBoost.

---

### XGBoost

Results:

* Accuracy: 98.2%
* Precision: 93.5%
* Recall: 50.7%
* F1 Score: 0.658
* ROC-AUC: 0.951

Observation:

Provided the best balance between fraud detection capability and false positive control.

---

## Why XGBoost Was Selected

Multiple machine learning algorithms were evaluated.

* Logistic Regression produced excessive false positives.
* Random Forest achieved high precision but missed many fraud cases.
* CatBoost achieved lower ROC-AUC and F1-score than XGBoost.

XGBoost consistently delivered the strongest overall performance and remained stable during cross-validation.

For these reasons, XGBoost was selected as the final model.

---

## Threshold Tuning

By default, XGBoost predicts fraud when probability exceeds 0.50.

Several thresholds were tested.

Best Result:

Threshold = 0.20

Performance:

* Precision: 0.773
* Recall: 0.666
* F1 Score: 0.716

This improved fraud detection performance without retraining the model.

---

## Cross Validation

5-Fold Stratified Cross Validation was performed.

Results:

* Fold 1: 0.9502
* Fold 2: 0.9503
* Fold 3: 0.9484
* Fold 4: 0.9487
* Fold 5: 0.9483

Mean ROC-AUC:

* 0.9492

The low variance across folds indicates strong model stability and good generalization.

---

## Final Results

Best Model:

* XGBoost

Performance:

* ROC-AUC: 0.951
* Cross Validation ROC-AUC: 0.949
* Best F1 Score: 0.716

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* CatBoost
* SHAP
* Jupyter Notebook
* Git
* GitHub

---

## Key Learnings

* Memory optimization is critical for large datasets.
* Accuracy is not suitable for highly imbalanced problems.
* Threshold tuning can significantly improve fraud detection.
* Ensemble boosting methods outperform traditional ML models on complex tabular datasets.
* Cross-validation is essential for measuring model stability.

---

## Future Improvements

* Optuna Hyperparameter Optimization
* LightGBM Comparison
* Advanced Feature Selection
* Real-Time Fraud Detection Pipeline
* Model Deployment using Streamlit
