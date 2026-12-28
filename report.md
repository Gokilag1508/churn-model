# Employee Attrition Prediction Report

## Problem

The goal of this project is to predict whether an employee is likely to leave the company or stay. This can help the HR team identify employees who may leave and take steps to improve employee retention.

## Data

For this project, I used the IBM HR Employee Attrition dataset. The dataset contains employee details such as age, department, job role, monthly income, overtime, years at the company, education, and other information. The target column is **Attrition**, which has **Yes** and **No** values.

## Method

First, I explored the dataset and checked for missing values, duplicate records, and class imbalance. I created new features and used a ColumnTransformer and Pipeline for data preprocessing. Then I trained three machine learning models: Logistic Regression, Random Forest, and XGBoost. I tuned the Random Forest and XGBoost models using RandomizedSearchCV and compared their performance using ROC-AUC and F1 Score. Finally, I selected the best-performing model.

## Results

The final model was evaluated using the test dataset. I measured the ROC-AUC score, F1 Score, and confusion matrix to check the model's performance. I also created a feature importance chart to understand which features had the biggest impact on employee attrition.

## Limitations

This model was trained using one dataset, so its performance may be different for other companies or different employee data. The prediction quality also depends on the quality of the input data.

## Recommendations

The company can use this model to identify employees who are at a higher risk of leaving. HR can provide support, review workload, career growth, or other retention strategies for these employees. The model should also be updated with new employee data regularly to improve its performance.