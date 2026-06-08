IEEE-CIS Fraud Detection using Machine Learning
Project Overview
Financial fraud detection is a highly imbalanced classification problem where fraudulent transactions represent only a small fraction of all transactions. The objective of this project is to identify fraudulent transactions while minimizing false alarms.

This project was built using the IEEE-CIS Fraud Detection dataset and follows a complete machine learning workflow including data preprocessing, memory optimization, feature engineering, model comparison, explainability, and cross-validation.

Dataset Description
The dataset contains:

590,540 transactions
More than 430 features
Transaction information
Identity information
Device information
Email-related information
Anonymized engineered features
Target Variable:

isFraud = 1 → Fraudulent Transaction
isFraud = 0 → Legitimate Transaction
Class Distribution:

Non-Fraud: 96.5%
Fraud: 3.5%
This severe class imbalance makes fraud detection challenging because accuracy alone becomes a misleading metric.

Understanding the Feature Groups
The dataset contains several groups of features.

Transaction Features
Examples:

TransactionAmt
TransactionDT
ProductCD
These represent transaction-related information such as amount, timing, and transaction category.


Card Features
Examples:

card1
card2
card3
card4
card5
card6
These contain card-related information.

Email Features
Examples:

P_emaildomain
R_emaildomain
These represent purchaser and recipient email domains.

Identity Features
Examples:

id_01
id_12
id_30
id_33
These contain identity, browser, device, and operating system information.

D Features
Examples:

D1
D2
D7
D14
The exact meaning of these features was intentionally hidden by IEEE to preserve privacy.

Community analysis suggests that these features are related to time-based and behavioral information.

V Features
Examples:

V1
V2
V100
V201
V258
These are anonymized engineered features.

Unlike PCA-transformed variables, the V-features are believed to be aggregated risk signals, interaction variables, and behavioral indicators generated during feature engineering.

The exact meaning of these variables is unknown.

Why We Do Not Focus on Individual V or D Features
Many of the most important variables in the dataset are anonymized.

Examples:

V201
V258
V257
D7
Since their true meaning is unavailable, interpreting them individually provides limited value.

Instead of trying to understand each feature manually, the project focuses on:

Feature importance
SHAP explainability
Model performance
Cross-validation stability
This approach reflects real-world machine learning practice where prediction quality is often more important than knowing the exact business meaning of every engineered feature.

Memory Optimization
Initial memory usage:

2514 MB

After optimization:

944 MB

Techniques used:

Integer downcasting
Float downcasting
Category conversion
Removal of unnecessary memory overhead
Memory reduction achieved:

62%

This significantly improved processing efficiency and training speed.

Missing Value Analysis
The dataset contains numerous features with extremely high missing percentages.

Steps performed:

Identified features with more than 95% missing values.
Removed highly sparse features.
Preserved potentially useful features even when missing values were high.
Filled numerical missing values using median imputation.
Encoded categorical features after handling missing values.
Feature Engineering
Created additional features:

TransactionAmt_log
Transaction amounts are highly skewed.

A logarithmic transformation was applied to reduce skewness and improve model learning.

Has_P_email
Indicates whether purchaser email information exists.

Has_R_email
Indicates whether recipient email information exists.

Has_DeviceInfo
Indicates whether device information is available.

Why Multiple Models Were Tested
Machine learning projects should not rely on a single algorithm.

Different models learn different patterns.

The purpose of testing multiple models was to understand:

Which model handles class imbalance better
Which model generalizes best
Which model produces the highest fraud detection performance
Model Comparison
Logistic Regression
Results:

Accuracy: 82.6%
Precision: 13.5%
Recall: 73.4%
F1 Score: 0.228
Observation:

The model achieved high recall but produced many false alarms.

Random Forest
Results:

Accuracy: 97.9%
Precision: 95.0%
Recall: 41.3%
F1 Score: 0.576
Observation:

The model was highly conservative and missed many fraud cases.

XGBoost
Results:

Accuracy: 98.2%
Precision: 93.5%
Recall: 50.7%
F1 Score: 0.658
ROC-AUC: 0.951
Observation:

XGBoost achieved the best balance between fraud detection and false positive control.

CatBoost
Results:

Accuracy: 97.8%
Precision: 92.4%
Recall: 39.3%
F1 Score: 0.551
ROC-AUC: 0.908
Observation:

CatBoost underperformed compared to XGBoost on this dataset.

Threshold Tuning
By default, XGBoost predicts fraud when probability exceeds 0.50.

Several thresholds were evaluated.

Best Result:

Threshold = 0.20

Performance:

Precision: 0.773
Recall: 0.666
F1 Score: 0.716
This significantly improved fraud detection without retraining the model.

Model Explainability
SHAP was used to explain model predictions.

Top contributing features included:

V201
V258
V257
V244
V70
card6
SHAP helped identify which features most strongly influenced fraud predictions.

Cross Validation
5-Fold Stratified Cross Validation was performed.

Results:

Fold 1: 0.9502
Fold 2: 0.9503
Fold 3: 0.9484
Fold 4: 0.9487
Fold 5: 0.9483
Mean ROC-AUC:

0.9492

The low variance across folds indicates strong model stability and good generalization.

Final Results
Best Model:

XGBoost

Best ROC-AUC:

0.951

Cross Validation ROC-AUC:

0.949

Best F1 Score:

0.716

Key Learnings
Memory optimization is critical when working with large datasets.
Accuracy is not an appropriate metric for highly imbalanced problems.
Threshold tuning can significantly improve fraud detection performance.
Explainability techniques such as SHAP provide valuable model insights.
Gradient boosting methods outperform traditional machine learning models on complex tabular fraud datasets.