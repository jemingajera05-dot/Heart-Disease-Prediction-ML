# ❤️ Heart Disease Prediction Using Machine Learning

## 📌 Project Overview

This project focuses on predicting the presence of heart disease using Machine Learning classification algorithms.

The model analyzes patient health-related information, including age, blood pressure, cholesterol levels, chest pain type, maximum heart rate, and other cardiovascular indicators to predict whether heart disease is present.

The project covers the complete Machine Learning workflow, including data preprocessing, Exploratory Data Analysis (EDA), model training, evaluation, and model saving.

## 🎯 Project Objective

The main objective is to build a Machine Learning classification model that predicts the presence of heart disease.

**Target Variable:** `heart_disease_present`

- 0 – No Heart Disease
- 1 – Heart Disease Present

## 📂 Dataset Information

The dataset is based on the DrivenData Heart Disease Prediction challenge.

- Total Records: 180 patients
- Input Features: 13
- Target Variable: `heart_disease_present`
- Dataset Files: `values.csv` and `labels.csv`
- Unique Identifier: `patient_id`

The two datasets are merged using `patient_id`.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## ⚙️ Project Workflow

1. Data Loading and Understanding
2. Data Merging
3. Data Cleaning and Inspection
4. Exploratory Data Analysis (EDA)
5. Data Visualization
6. Missing Value and Duplicate Checking
7. Feature Selection
8. Train-Test Split (80:20)
9. Data Preprocessing
10. Feature Scaling and Encoding
11. Machine Learning Model Training
12. Model Comparison and Evaluation
13. Best Model Selection
14. Model Saving using Pickle
15. Cross-Validation

## 🤖 Machine Learning Algorithms

The following classification algorithms were implemented:

1. Logistic Regression
2. Random Forest Classifier
3. Gradient Boosting Classifier

**Best Performing Model: Gradient Boosting Classifier**

## 📊 Model Performance

The following results were obtained on the test dataset:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 91.67% |
| Precision | 84.21% |
| Recall | 100% |
| F1-Score | 91.43% |
| ROC-AUC | 95.62% |

### Cross-Validation Results

- Cross-Validation Technique: 5-Fold
- Mean ROC-AUC Score: 86.2%
- Standard Deviation: 0.053

## 📈 Model Evaluation

The models were evaluated using the following metrics:

- Accuracy Score
- Precision Score
- Recall Score
- F1-Score
- ROC-AUC Score
- Confusion Matrix
- ROC Curve
- 5-Fold Cross-Validation

## 📁 Project Structure

```text
Heart-Disease-Prediction-ML/
│
├── values.csv
├── labels.csv
├── Heart_Disease_Prediction.ipynb
├── heart_model.pkl
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Heart-Disease-Prediction-ML.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Heart-Disease-Prediction-ML
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Launch Jupyter Notebook

```bash
jupyter
