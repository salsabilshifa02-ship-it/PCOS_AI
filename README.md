
#  PCOS-AI: AI-Based PCOS Risk Assessment System

##  Project Overview

PCOS-AI is an academic project that uses Machine Learning and an Expert System to identify PCOS-related risk patterns.

The system collects user information, analyzes different symptoms and physical factors, and provides an assessment based on Machine Learning predictions and rule-based logic.

##  Project Objectives

- To analyze PCOS-related patient data.
- To perform Exploratory Data Analysis (EDA).
- To train and evaluate Machine Learning models.
- To compare Logistic Regression and Random Forest.
- To identify important features using SHAP.
- To develop a user-friendly web application using Streamlit.

## Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- SHAP
- Streamlit
- Joblib

##  Machine Learning Algorithms

This project uses:

1. Logistic Regression
2. Random Forest Classifier

Random Forest is used for the final user-input prediction.

##  Expert System

The project also includes a rule-based Expert System using IF-THEN conditions.

It considers the following factors:

- Irregular menstrual cycle
- Weight gain
- Skin darkening
- Excess hair growth
- Pimples
- Frequent fast food consumption
- BMI
- Right and left follicle count

Based on the number of detected factors, the system generates three rule-based categories:

- Low Risk
- Moderate Risk
- High Risk

These are project-defined categories, not clinically validated risk levels.

##  Application Features

- Interactive Streamlit web interface
- User information input form
- Random Forest prediction
- Expert System assessment
- Detected factors display
- Final assessment result

##  Project Structure

```text
PCOS-AI/
│
├── app.py
├── pcos_model.pkl
├── requirements.txt
└── README.md
```

##  Installation and Usage

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd PCOS-AI
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

## Dataset

The project uses a PCOS-related dataset for data analysis and model training.

Dataset Source: Add your original dataset link here.

##  Model Evaluation

The Machine Learning models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

SHAP is also used to understand feature importance and model predictions.

##  Disclaimer

This application is developed for academic and educational purposes only.

It is not a medical diagnostic tool and cannot replace professional medical advice or clinical evaluation.

##  Project Information

- **Project Name:** PCOS-AI
- **Project Type:** Academic Machine Learning Project
- **Application Framework:** Streamlit
- **Main Approach:** Machine Learning + Expert System
