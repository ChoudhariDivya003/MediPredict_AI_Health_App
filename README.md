# 🏥 MediPredict AI - Health Prediction System


## Project Overview

MediPredict AI is a Python-based healthcare prediction application that uses Machine Learning to analyze patient blood test results and predict possible health risk levels.

The system manages patient records, performs CRUD operations, stores data permanently, and generates AI-based health remarks.


## Features

- Add Patient Records
- View Patient Details
- Update Patient Information
- Delete Patient Records
- AI/ML Health Risk Prediction
- Data Validation
- Health Analytics Dashboard
- SQLite Database Integration


## Technology Stack

Frontend:
- Streamlit

Backend:
- Python

Database:
- SQLite

Machine Learning:
- Scikit-learn Decision Tree Classifier


## Patient Data Fields

- Full Name
- Date Of Birth
- Email Address
- Glucose Level
- Haemoglobin Level
- Cholesterol Level
- AI Generated Remarks


## Machine Learning Approach

The application uses Decision Tree Classification.

Input Features:
- Glucose
- Haemoglobin
- Cholesterol

Output:
- Healthy
- Moderate Risk
- High Risk


## Installation


Clone repository

```bash
git clone your-repository-link
```

Install dependencies

```bash
pip install -r requirements.txt
```


Run Application

```bash
streamlit run app.py
```


## Project Structure

```
MediPredict_AI_Health_App

│
├── app.py
├── database.py
├── ml_model.py
├── health_model.pkl
├── requirements.txt
└── README.md

```


## Developed By

Divya Choudhari